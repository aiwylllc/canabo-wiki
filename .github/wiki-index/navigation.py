import math
import posixpath
import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from datetime import UTC, datetime

import yaml

INDEX = "index.md"
README = "README.md"
KINDS = {"knowledge", "procedure", "fact"}
RESERVED = {"knowledge", "procedures", "facts", "curated", "docs", "scripts", "skills", "infra"}
SEGMENT = re.compile(r"[a-z0-9][a-z0-9_-]*")
FRONTMATTER = re.compile(r"\A---[ \t]*\n(.*?)^---[ \t]*(?:\n|\Z)", re.MULTILINE | re.DOTALL)
GENERATOR = "process:canabo-curator-bot"
TERMS_LICENSE = "LicenseRef-Canabo-Terms"
LEGACY_LICENSE = "CC-BY-4.0"
LEGACY_TOPICS = {"facts": "", "knowledge/organization": "organization"}
LEGACY_ENTRY_KEY = re.compile(r"(?:^|[{,])[ \t]*[\"']?x-canabo-(?:id|kind)[\"']?[ \t]*:", re.MULTILINE)
STAGING_FIXTURE_NAVIGATION = {
    INDEX, "facts/index.md", "knowledge/index.md", "knowledge/organization/index.md",
}
LABELS = {
    "security": "セキュリティ",
    "ops": "運用",
    "db": "データベース",
    "organization": "組織",
    "uncategorized": "未分類",
}


def is_topic_path(path: str) -> bool:
    return (
        len(path) <= 512
        and path.partition("/")[0] not in RESERVED
        and all(SEGMENT.fullmatch(part) for part in path.split("/"))
    )


def is_entry_path(path: str) -> bool:
    topic, _, name = path.rpartition("/")
    return (
        len(path) <= 512
        and is_topic_path(topic)
        and name.endswith(".md")
        and name.lower() not in (INDEX, "readme.md")
        and SEGMENT.fullmatch(name[:-3]) is not None
    )


class OkfLoader(yaml.SafeLoader):
    yaml_implicit_resolvers = {
        initial: [
            (tag, pattern)
            for tag, pattern in resolvers
            if tag not in {"tag:yaml.org,2002:bool", "tag:yaml.org,2002:timestamp"}
        ]
        for initial, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
    }


OkfLoader.add_implicit_resolver(
    "tag:yaml.org,2002:bool",
    re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"),
    "tTfF",
)


class _PageLoader(OkfLoader):
    yaml_implicit_resolvers = {
        initial: [
            (tag, pattern) for tag, pattern in resolvers
            if tag in {"tag:yaml.org,2002:bool", "tag:yaml.org,2002:null"}
        ]
        for initial, resolvers in OkfLoader.yaml_implicit_resolvers.items()
    }

    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep)
        if len(result) != len(node.value):
            raise ValueError("Duplicate frontmatter key")
        return result


_PageLoader.add_implicit_resolver(
    "tag:yaml.org,2002:int",
    re.compile(r"(?:[-+]?[0-9]+|0o[0-7]+|0x[0-9a-fA-F]+)\Z"),
    "-+0123456789",
)
_PageLoader.add_implicit_resolver(
    "tag:yaml.org,2002:float",
    re.compile(
        r"(?:[-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][-+]?[0-9]+)?|"
        r"[-+]?\.(?:inf|Inf|INF)|\.(?:nan|NaN|NAN))\Z"
    ),
    "-+.0123456789",
)


_TAG = "tag:yaml.org,2002:"
_CORE_SCALARS = {_TAG + name for name in ("int", "float", "bool", "null")}
_TIMESTAMP = re.compile(
    r"[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}"
    r"(?:(?:[Tt]|[ \t]+)[0-9]{1,2}:[0-9]{1,2}:[0-9]{1,2}(?:\.[0-9]+)?"
    r"(?:[ \t]*(?:Z|[-+][012]?[0-9](?::[0-9]{2})?))?)?"
)


class _AliasNode(yaml.Node):
    def __init__(self, target: yaml.Node, event: yaml.AliasEvent):
        super().__init__(None, target, event.start_mark, event.end_mark)
        self.target = target


@dataclass(frozen=True)
class _TaggedScalar:
    tag: str
    value: str


class _EntryLoader(_PageLoader):
    yaml_constructors = yaml.constructor.SafeConstructor.yaml_constructors.copy()
    yaml_multi_constructors = {}

    def __init__(self, source: str):
        super().__init__(source)
        self.source = source
        self.aliases: dict[yaml.Node, tuple[int, int]] = {}

    def compose_node(self, parent, index):
        event = self.peek_event()
        if isinstance(event, yaml.AliasEvent):
            target = super().compose_node(parent, index)
            count, weight = self.aliases.get(target, (1, 0))
            count += 1
            weight = weight or self.alias_weight(target)
            if count * weight > 100:
                raise yaml.YAMLError("Excessive alias expansion")
            self.aliases[target] = count, weight
            return _AliasNode(target, event)
        if event.anchor is not None:
            self.anchors.pop(event.anchor, None)
        if isinstance(event, yaml.ScalarEvent):
            if isinstance(parent, yaml.MappingNode) and index is None:
                if event.tag not in (None, _TAG + "str"):
                    raise yaml.YAMLError("Expected a string key")
                event.tag = _TAG + "str"
            elif event.tag == "!":
                event.tag = _TAG + "str"
            elif event.tag and parent and parent.tag == _TAG + "set":
                raise yaml.YAMLError("Tagged set member")
            elif event.tag in _CORE_SCALARS and (
                "\n" in event.value or self.resolve(yaml.ScalarNode, event.value, (True, False)) != event.tag
            ):
                raise yaml.YAMLError("Invalid core scalar")
        node = super().compose_node(parent, index)
        if isinstance(event, yaml.MappingStartEvent):
            if isinstance(parent, yaml.MappingNode) and not node.flow_style and node.value:
                first = node.value[0][0]
                if (
                    isinstance(first, yaml.ScalarNode) and not first.value and not first.style
                    and first.start_mark.index == event.end_mark.index
                ):
                    raise yaml.YAMLError("Missing block mapping key")
            if node.tag == _TAG + "set":
                self.validate_set(node, event.end_mark.column)
        return node

    def alias_weight(self, node):
        if isinstance(node, _AliasNode):
            count, weight = self.aliases.get(node.target, (1, 0))
            return count * weight
        if isinstance(node, yaml.MappingNode):
            return max((self.alias_weight(child) for pair in node.value for child in pair), default=0)
        if isinstance(node, yaml.SequenceNode):
            return max(map(self.alias_weight, node.value), default=0)
        return 1

    def construct_mapping(self, node, deep=False):
        if not isinstance(node, yaml.MappingNode):
            raise yaml.YAMLError("Expected a mapping")
        result = {}
        for key, value in node.value:
            if not isinstance(key, yaml.ScalarNode) or key.value in result:
                raise yaml.YAMLError("Invalid or duplicate key")
            result[key.value] = self.construct_object(value, deep=deep)
        return result

    def construct_extension(self, node):
        if isinstance(node, _AliasNode):
            return self.construct_object(node.target)
        if isinstance(node, yaml.ScalarNode):
            return self.construct_scalar(node)
        if isinstance(node, yaml.SequenceNode):
            return self.construct_yaml_seq(node)
        return self.construct_yaml_map(node)

    def construct_scalar(self, node: yaml.ScalarNode) -> str:
        if not isinstance(node, yaml.ScalarNode):
            raise yaml.YAMLError("Expected a scalar")
        return node.value

    def construct_integer(self, node: yaml.ScalarNode) -> int | float:
        value = self.construct_scalar(node)
        if value.startswith(("0x", "0o")):
            return int(value, 0)
        return float(value)

    def construct_tagged_scalar(self, node: yaml.ScalarNode) -> _TaggedScalar:
        value = self.construct_scalar(node)
        if node.tag == _TAG + "timestamp" and not _TIMESTAMP.fullmatch(value):
            raise yaml.YAMLError("Invalid timestamp")
        return _TaggedScalar(node.tag, value)

    def validate_set(self, node: yaml.MappingNode, indent: int) -> None:
        for i, (key, value) in enumerate(node.value):
            if not isinstance(value, yaml.ScalarNode) or value.tag != _TAG + "null":
                raise yaml.YAMLError("Expected null set members")
            gap = self.source[key.end_mark.index:value.end_mark.index]
            if not any(line.lstrip().startswith(":") for line in gap.splitlines()):
                continue
            last = i + 1 == len(node.value)
            end = node.end_mark if last else node.value[i + 1][0].start_mark
            tail = self.source[value.end_mark.index:end.index]
            if "#" in gap or _set_value_comment(
                tail, empty=not value.value, last=last, flow=node.flow_style, indent=indent
            ):
                raise yaml.YAMLError("Comment on set value")

    def construct_pairs(self, node: yaml.SequenceNode) -> list[tuple] | tuple[tuple, ...]:
        if not isinstance(node, yaml.SequenceNode):
            raise yaml.YAMLError("Expected a sequence of pairs")
        ordered = node.tag == _TAG + "omap"
        keys = set()
        pairs = []
        for item in node.value:
            value = self.construct_object(item, deep=True)
            if isinstance(item, yaml.MappingNode):
                if len(item.value) > 1:
                    raise yaml.YAMLError("Expected a single pair")
                key = next(iter(value), None)
                value = value.get(key) if isinstance(value, dict) else None
            else:
                key, value = value, None
            if ordered:
                identity = _ordered_key(key)
                if identity in keys:
                    raise yaml.YAMLError("Duplicate ordered key")
                keys.add(identity)
            pairs.append((key, value))
        return tuple(pairs) if ordered else pairs


def _set_value_comment(tail: str, *, empty: bool, last: bool, flow: bool, indent: int) -> bool:
    before, comment, text = tail.partition("#")
    if not comment:
        return False
    if flow:
        _, comma, after = before.partition(",")
        if not comma:
            return empty or "\n" not in before
        return not last and "\n" not in after and bool(text.partition("\n")[0])
    if "\n" not in before or len(before.rpartition("\n")[2]) > indent:
        return True
    return empty and (last or before.count("\n") == 1)


def _ordered_key(key: object) -> tuple:
    if isinstance(key, (bool, str)) or key is None:
        return type(key), key
    if isinstance(key, (int, float)):
        try:
            number = float(key)
        except OverflowError:
            number = math.inf if key > 0 else -math.inf
        return "number", "NaN" if math.isnan(number) else number
    return "object", id(key)


_EntryLoader.add_constructor(None, _EntryLoader.construct_extension)
_EntryLoader.add_constructor(_TAG + "int", _EntryLoader.construct_integer)
for _name in ("timestamp", "binary", "merge"):
    _EntryLoader.add_constructor(_TAG + _name, _EntryLoader.construct_tagged_scalar)
for _name in ("pairs", "omap"):
    _EntryLoader.add_constructor(_TAG + _name, _EntryLoader.construct_pairs)


def load_entry_yaml(source: str) -> tuple[dict[str, object], bool]:
    loader = None
    try:
        loader = _EntryLoader(source)
        root = loader.get_single_node()
        if not isinstance(root, yaml.MappingNode):
            raise ValueError("Expected a mapping")
        values = loader.construct_document(root)
        if not isinstance(values, dict):
            raise ValueError("Expected a mapping")
        return values, root.flow_style
    except (yaml.YAMLError, RecursionError, ValueError, OverflowError):
        raise ValueError("Invalid entry frontmatter") from None
    finally:
        if loader is not None:
            loader.dispose()


def _split_document(data: bytes, path: str) -> tuple[str, str]:
    text = data.decode("utf-8-sig").replace("\r\n", "\n")
    match = FRONTMATTER.match(text)
    if not match:
        raise ValueError(f"Missing frontmatter in {path}")
    return match[1], text[match.end():]


def entry_document(data: bytes, path: str) -> tuple[dict[str, object], str]:
    source, body = _split_document(data, path)
    try:
        metadata, _ = load_entry_yaml(source)
    except ValueError:
        raise ValueError(f"Invalid frontmatter in {path}") from None
    return metadata, body


def _page_document(data: bytes, path: str) -> tuple[dict, str]:
    source, body = _split_document(data, path)
    try:
        metadata = yaml.load(source, Loader=_PageLoader)
    except (yaml.YAMLError, RecursionError, ValueError, OverflowError, AttributeError, KeyError, IndexError):
        raise ValueError(f"Invalid frontmatter in {path}") from None
    if not isinstance(metadata, dict):
        raise ValueError(f"Invalid frontmatter in {path}")
    return metadata, body


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _label(value: str) -> str:
    return re.sub(r"[\\\x60*_{}\[\]()<>#!|~&]", lambda m: f"&#{ord(m[0])};", " ".join(value.split()))


@dataclass
class _Topic:
    children: set[str] = field(default_factory=set)
    posts: dict[str, str] = field(default_factory=dict)
    count: int = 0


@dataclass(frozen=True)
class _Post:
    entry_id: str
    title: str
    retired: bool


def _post(path: str, data: bytes) -> _Post:
    if len(data) > 100_000:
        raise ValueError(f"Entry too large: {path}")
    metadata, _ = entry_document(data, path)
    entry_id = metadata.get("x-canabo-id")
    title = metadata.get("title")
    kind = metadata.get("x-canabo-kind")
    successor = metadata.get("superseded_by")
    if (
        not _text(entry_id) or not re.fullmatch(r"[0-9A-HJKMNP-TV-Z]{26}", entry_id)
        or not _text(title) or not _text(kind) or kind not in KINDS
        or successor is not None and not _text(successor)
    ):
        raise ValueError(f"Invalid entry metadata: {path}")
    return _Post(entry_id, title, bool(successor))


def legacy_topic(path: str) -> str | None:
    parent, _, name = path.rpartition("/")
    if not name.lower().endswith(".md") or name.lower() in (INDEX, "readme.md"):
        return None
    return LEGACY_TOPICS.get(parent)


def legacy_post(path: str, data: bytes) -> _Post | None:
    text = data.decode("utf-8-sig").replace("\r\n", "\n")
    match = FRONTMATTER.match(text)
    source = match[1] if match else text if text.split("\n", 1)[0].rstrip() == "---" else ""
    if not LEGACY_ENTRY_KEY.search(source):
        return None
    if len(path) > 512 or not is_entry_path("legacy/" + path.rpartition("/")[2]):
        raise ValueError(f"Invalid entry path: {path}")
    return _post(path, data)


def _topics(files: Mapping[str, bytes], repository: str) -> dict[str, _Topic]:
    topics = {"": _Topic()}
    ids = set()
    for path, data in files.items():
        if path.startswith("/") or "\\" in path:
            raise ValueError(f"Invalid bundle path: {path}")
        if not path.lower().endswith(".md"):
            continue
        topic, _, name = path.rpartition("/")
        if path.partition("/")[0] in RESERVED:
            topic = legacy_topic(path) if repository == STAGING_WIKI else None
            if topic is None:
                continue
            post = legacy_post(path, data)
            if post is None:
                continue
        elif name.lower() == README.lower() and (not topic or is_topic_path(topic)):
            if not topic or f"{topic}/{INDEX}" not in files:
                continue
            post = None
        elif name == INDEX and (not topic or is_topic_path(topic)):
            continue
        else:
            if not is_entry_path(path):
                if not topic and b"x-canabo-" not in data and name.lower() not in (INDEX, "readme.md"):
                    continue
                raise ValueError(f"Invalid entry path: {path}")
            post = _post(path, data)
        parent = ""
        for segment in topic.split("/") if topic else ():
            topics[parent].children.add(segment)
            if post is not None:
                topics[parent].count += 1
            parent += segment + "/"
            topics.setdefault(parent, _Topic())
        if post is None:
            continue
        if post.entry_id in ids:
            raise ValueError(f"Duplicate entry ID in {path}")
        ids.add(post.entry_id)
        topics[parent].count += 1
        link = posixpath.relpath(path, topic or ".")
        if not link.startswith("../"):
            link = "./" + link
        retired = "（退役済み）" if post.retired else ""
        topics[parent].posts[path] = f"- [{_label(post.title)}]({link}){retired}"
    return topics


def _title(segment: str) -> str:
    return LABELS.get(segment, re.sub("[-_]+", " ", segment).strip())


def _has_curated_listings(files: Mapping[str, bytes]) -> bool:
    root = files.get(f"curated/{INDEX}")
    if root is None:
        return False
    if re.search(rb"\]\(\./[^/\s)]+/index\.md\)", root):
        return True
    return any(
        path.startswith("curated/") and path.count("/") == 2 and path.endswith("/" + INDEX)
        for path in files
    )


def _body(prefix: str, topics: dict[str, _Topic], curated: bool, title: str) -> str:
    topic = topics[prefix]
    lines = [f"# {title}", ""]
    if prefix:
        lines.extend(["[上の分野へ](../index.md)", ""])
    else:
        lines.extend(["## 分野から探す", ""])
    for child in sorted(topic.children):
        count = topics[prefix + child + "/"].count
        lines.append(f"- [{_title(child)}](./{child}/index.md) ({count} 件)")
    if topic.children and topic.posts:
        lines.append("")
    lines.extend(topic.posts[name] for name in sorted(topic.posts))
    if not prefix:
        if not topic.count:
            lines.append("まだ投稿はありません。")
        if curated:
            lines.extend(["", "[分野を横断して読む](./curated/index.md)"])
    return "\n" + "\n".join(lines) + "\n"


NORMAL_WIKI = "aiwylllc/canabo-wiki"
STAGING_WIKI = "aiwylllc/canabo-wiki-dev"


def _valid_time(value: object) -> bool:
    if not isinstance(value, str) or not re.fullmatch(
        r"\d{4}-\d\d-\d\d[Tt]\d\d:\d\d:\d\d(?:\.\d+)?(?:[Zz]|\+00:00)", value
    ):
        return False
    try:
        datetime.fromisoformat(value.upper())
        return True
    except ValueError:
        return False


def navigation(files: Mapping[str, bytes], base_utc: datetime, *,
               repository: str = NORMAL_WIKI,
               fixture_root: bytes | None = None) -> dict[str, bytes | None]:
    if repository not in (NORMAL_WIKI, STAGING_WIKI) or (
        fixture_root is not None and (repository != STAGING_WIKI or STAGING_FIXTURE_NAVIGATION & files.keys())
    ):
        raise ValueError("Invalid Wiki navigation repository")
    if base_utc.utcoffset() is None:
        raise ValueError("Missing base time zone")
    at = base_utc.astimezone(UTC).isoformat().replace("+00:00", "Z")
    topics = _topics(files, repository)
    indexes = {}
    for path, data in files.items():
        topic, _, name = path.rpartition("/")
        if name != INDEX or (topic and not is_topic_path(topic)):
            continue
        meta, body = _page_document(data, path)
        generated = meta.get("generated")
        if (
            meta.get("type") != "Index" or not isinstance(generated, dict)
            or generated.get("by") != GENERATOR
            or "x-canabo-id" in meta or "x-canabo-kind" in meta
            or meta.get("x-canabo-index-level") not in (("limb", "leaf") if topic else ("root",))
        ):
            raise ValueError(f"Unmanaged index: {path}")
        indexes[path[:-len(INDEX)]] = (meta, body)

    root = _page_document(fixture_root, INDEX)[0] if fixture_root is not None else indexes.get("", ({}, ""))[0]
    raw_license = root.get("license")
    license_name = (
        TERMS_LICENSE if raw_license is None or raw_license == LEGACY_LICENSE else raw_license
    )
    bundle_id = root.get("x-canabo-bundle-id", "canabo-core")
    if not _text(license_name) or not _text(bundle_id):
        raise ValueError("Invalid bundle license or ID")

    delta = {}
    for prefix in sorted(topics.keys() | indexes.keys()):
        previous, prior_body = indexes.get(prefix, ({}, ""))
        index = prefix + INDEX
        title = _title(prefix.split("/")[-2]) if prefix else "canabo Wiki"
        if prefix not in topics:
            delta[index] = None
            continue
        body = _body(prefix, topics, _has_curated_listings(files), title)
        level = "limb" if topics[prefix].children else "leaf"
        prior_time = previous.get("generated", {}).get("at")
        metadata = {
            **previous, "okf_version": "0.3", "license": license_name,
            "type": "Index", "title": title,
            "generated": {"at": prior_time, "by": GENERATOR},
            "x-canabo-index-level": level if prefix else "root",
            "x-canabo-bundle-id": bundle_id,
        }
        if previous == metadata and prior_body == body and _valid_time(prior_time):
            continue
        metadata["generated"]["at"] = at
        header = yaml.safe_dump(metadata, allow_unicode=True, sort_keys=False)
        delta[index] = f"---\n{header}---\n{body}".encode()
    return delta
