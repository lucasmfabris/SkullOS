#!/usr/bin/env python3
"""SkullOS licence audit.

Reads the licence of each emulator package from its package.mk file.
Step 1: the package names are given on the command line.
"""

import re
import sys
from pathlib import Path


def index_packages(repo):
    """Return {package name: path to its package.mk}.

    The same package can exist in packages/ and in projects/ROCKNIX/packages/.
    ROCKNIX's own version is the one used in the build, so it wins.
    """
    packages = {}
    for path in repo.rglob("package.mk"):
        name = path.parent.name
        if name not in packages or "projects/ROCKNIX" in path.as_posix():
            packages[name] = path
    return packages


def read_field(package_file, field):
    """Return the value of a field like PKG_LICENSE, or 'unknown'."""
    text = package_file.read_text(errors="ignore")
    match = re.search(rf'^{field}="([^"]*)"', text, re.MULTILINE)
    if match:
        return match.group(1)
    return "unknown"


def main():
    if len(sys.argv) < 3:
        print("Usage: licence_audit.py <repo folder> <package> [<package> ...]")
        sys.exit(1)

    repo = Path(sys.argv[1]).expanduser()
    names = sys.argv[2:]
    packages = index_packages(repo)

    for name in names:
        path = packages.get(name)
        if path is None:
            print(f"{name}: package not found")
            continue
        licence = read_field(path, "PKG_LICENSE")
        print(f"{name}: {licence}  ({path.relative_to(repo)})")


if __name__ == "__main__":
    main()