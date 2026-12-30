import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generation.navigation import NORMAL_WIKI, is_entry_path, is_topic_path, navigation
from generation.navigation_push import PushSnapshot

URL = "https://github.com/aiwylllc/canabo-wiki.git"
REF = "refs/heads/master"
BASE = "a41f023a99ceedb90434853919c709137097ed73"


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def changes(before, after):
    raw = git("diff-tree", "--no-commit-id", "--no-renames", "-r", "-z", "--name-only",
              before, after, "--")
    return frozenset(p.decode() for p in raw.split(b"\0") if p)


def snapshot(head, changed):
    files = {}
    for record in git("ls-tree", "-rz", head).split(b"\0")[:-1]:
        meta, name = record.split(b"\t", 1)
        mode, kind, oid = meta.split()
        if kind != b"blob" or mode != b"100644":
            raise ValueError("Unexpected Wiki tree mode")
        path = name.decode()
        if path.lower().endswith(".md"):
            files[path] = git("cat-file", "blob", oid.decode())
    stamp = int(git("show", "-s", "--format=%ct", head))
    return PushSnapshot(NORMAL_WIKI, head, datetime.fromtimestamp(stamp, timezone.utc), changed, files)


def prepare():
    git("fetch", "-q", "--no-tags", "--no-recurse-submodules", URL, REF)
    head = git("rev-parse", "FETCH_HEAD").decode().strip()
    git("merge-base", "--is-ancestor", BASE, head)
    prior = snapshot(BASE, frozenset())
    latest = snapshot(head, changes(BASE, head)).since(prior)
    # Include obsolete managed leaves even when intermediate moves cancel out.
    delta = navigation(latest.files, latest.committed_at, repository=latest.repository)
    if not delta:
        return head, "-"
    git("read-tree", head)
    records = []
    for path, data in sorted(delta.items()):
        topic, _, name = path.rpartition("/")
        if name != "index.md" or (topic and not is_topic_path(topic)):
            raise ValueError("Unexpected generated path")
        if data is None:
            record = b"0 " + b"0" * 40
        else:
            record = b"100644 " + git("hash-object", "-w", "--stdin", data=data).strip()
        records.append(record + b"\t" + path.encode() + b"\0")
    git("update-index", "-z", "--index-info", data=b"".join(records))
    tree = git("write-tree").decode().strip()
    if tree == git("rev-parse", head + "^{tree}").decode().strip():
        return head, "-"
    commit = git("commit-tree", tree, "-p", head, "-m", "分野別の目次を更新する")
    print("Generated", len(delta), "managed pages for", head, file=sys.stderr)
    return head, commit.decode().strip()


if sys.argv[1] == "classify":
    before, after = sys.argv[2:]
    if before == "0" * 40:
        before = BASE
    print("article=" + str(any(map(is_entry_path, changes(before, after)))).lower())
else:
    print(*prepare())
