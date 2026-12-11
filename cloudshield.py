"""Snapshot a local directory and report file integrity changes."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path


def snapshot(root):
    if not root.is_dir():
        raise ValueError("Expected a directory")
    def fail(error):
        raise error
    hashes = {}
    for folder, dirs, files in os.walk(root, onerror=fail):
        for name in files:
            path = Path(folder, name)
            if path.is_symlink() or not path.is_file():
                continue
            with path.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256")
            hashes[path.relative_to(root).as_posix()] = digest.hexdigest()
    return hashes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["baseline", "check"])
    parser.add_argument("directory", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        if args.manifest.resolve().is_relative_to(args.directory.resolve()):
            raise ValueError("Store the manifest outside the monitored directory")
        current = snapshot(args.directory)
        if args.mode == "baseline":
            with args.manifest.open("x", encoding="utf8") as output:
                json.dump(current, output, indent=2, sort_keys=True)
            return 0
        previous = json.loads(args.manifest.read_text(encoding="utf8"))
        if not isinstance(previous, dict) or not all(isinstance(v, str) and len(v) == 64 for v in previous.values()):
            raise ValueError("Invalid SHA-256 manifest")
        report = {
            "added": sorted(current.keys() - previous.keys()),
            "removed": sorted(previous.keys() - current.keys()),
            "modified": sorted(k for k in current.keys() & previous.keys() if current[k] != previous[k]),
        }
        print(json.dumps(report, indent=2))
        return int(any(report.values()))
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
