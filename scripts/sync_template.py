#!/usr/bin/env python3
"""Sync template-managed infrastructure files from the base GitHub repository."""

from __future__ import annotations

import argparse
import io
import json
import sys
import tarfile
import urllib.error
import urllib.request
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MARKER = ROOT / ".painless-template.json"


def fetch(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "painless-cross-agent-dev-template-sync"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def safe_relative(value: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"Unsafe managed path: {value}")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Report outdated files without writing.",
    )
    args = parser.parse_args()

    marker = json.loads(MARKER.read_text(encoding="utf-8"))
    if marker.get("bootstrap_state") == "template":
        print("Base template repository detected; template sync skipped.")
        return 0
    repository = str(marker.get("template") or "").strip()
    if not repository:
        print("Template repository is missing.", file=sys.stderr)
        return 1

    changed: list[str] = []
    errors: list[str] = []
    archive_url = f"https://github.com/{repository}/archive/refs/heads/main.tar.gz"
    try:
        archive_data = fetch(archive_url)
        archive = tarfile.open(fileobj=io.BytesIO(archive_data), mode="r:gz")
        members = {
            member.name: member
            for member in archive.getmembers()
            if member.isfile()
        }
        first = next(iter(members), "")
        prefix = first.split("/", 1)[0]
        if not prefix:
            raise ValueError("Template archive is empty")

        def read_member(relative: str) -> bytes:
            member = members.get(f"{prefix}/{relative}")
            if member is None:
                raise FileNotFoundError(relative)
            extracted = archive.extractfile(member)
            if extracted is None:
                raise FileNotFoundError(relative)
            return extracted.read()

        remote_marker = json.loads(
            read_member(".painless-template.json").decode("utf-8")
        )
    except (OSError, urllib.error.URLError, ValueError, tarfile.TarError, FileNotFoundError) as exc:
        print(f"Unable to read template archive: {exc}", file=sys.stderr)
        return 2
    managed = remote_marker.get("managed_files") or marker.get("managed_files") or []
    if not isinstance(managed, list):
        print("managed_files must be a list.", file=sys.stderr)
        return 1

    version_changed = marker.get("version") != remote_marker.get("version")
    managed_changed = marker.get("managed_files") != managed
    if version_changed or managed_changed:
        changed.append(".painless-template.json")
        if not args.check:
            marker["version"] = remote_marker.get("version", marker.get("version"))
            marker["managed_files"] = managed
            MARKER.write_text(
                json.dumps(marker, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    for value in managed:
        try:
            relative = safe_relative(str(value))
        except ValueError as exc:
            errors.append(str(exc))
            continue
        try:
            remote = read_member(relative.as_posix())
        except (FileNotFoundError, tarfile.TarError) as exc:
            errors.append(f"{relative}: {exc}")
            continue
        target = ROOT.joinpath(*relative.parts)
        local = target.read_bytes() if target.is_file() else None
        if local == remote:
            continue
        changed.append(relative.as_posix())
        if not args.check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(remote)
    archive.close()

    for item in changed:
        print(("OUTDATED: " if args.check else "UPDATED: ") + item)
    for error in errors:
        print("ERROR:", error, file=sys.stderr)
    if errors:
        return 2
    if args.check and changed:
        return 1
    print(
        f"Template sync: {len(changed)} updated, "
        f"{len(managed) - len(changed) - len(errors)} already current."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
