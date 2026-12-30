from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime
from types import MappingProxyType

from .navigation import INDEX, NORMAL_WIKI, STAGING_WIKI, is_entry_path, legacy_topic, navigation


@dataclass(frozen=True)
class PushSnapshot:
    repository: str
    head: str
    committed_at: datetime
    changed_paths: frozenset[str]
    files: Mapping[str, bytes]

    def __post_init__(self):
        if self.repository not in (NORMAL_WIKI, STAGING_WIKI) or not self.head:
            raise ValueError("Invalid Wiki snapshot")
        object.__setattr__(self, "changed_paths", frozenset(self.changed_paths))
        object.__setattr__(self, "files", MappingProxyType(dict(self.files)))

    def affected_pages(self) -> set[str]:
        pages = set()
        for path in self.changed_paths:
            if is_entry_path(path):
                topic = path.rpartition("/")[0]
            elif self.repository == STAGING_WIKI:
                topic = legacy_topic(path)
                if topic is None:
                    continue
            else:
                continue
            pages.add(INDEX)
            while topic:
                pages.add(f"{topic}/{INDEX}")
                topic = topic.rpartition("/")[0]
        return pages

    def index_delta(self) -> dict[str, bytes | None]:
        pages = self.affected_pages()
        if not pages:
            return {}
        rendered = navigation(self.files, self.committed_at, repository=self.repository)
        return {path: data for path, data in rendered.items() if path in pages}

    def since(self, previous: "PushSnapshot", *, pending: frozenset[str] = frozenset()) -> "PushSnapshot":
        if previous.repository != self.repository:
            raise ValueError("Wiki repository changed")
        changed = frozenset(
            path for path in previous.files.keys() | self.files.keys()
            if previous.files.get(path) != self.files.get(path)
        )
        return PushSnapshot(
            self.repository, self.head, self.committed_at,
            pending | changed | self.changed_paths, self.files,
        )

