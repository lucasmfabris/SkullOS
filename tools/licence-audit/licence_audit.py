#!/usr/bin/env python3
"""SkullOS licence audit.

Reads the licence of each emulator package from its package.mk file.
With no package names, it audits every emulator built for the R36S.
"""

import re
import sys
from pathlib import Path

# The file that lists every emulator in the build.
EMULATORS_FILE = Path("projects/ROCKNIX/packages/virtual/emulators/package.mk")

# The R36S uses the RK3326 chip.
DEVICE = "RK3326"

# Lines like PKG_EMUS="a b c" or LIBRETRO_CORES+=" d e".
LIST_ASSIGNMENT = re.compile(
    r'(PKG_EMUS|LIBRETRO_CORES|EMUS_32BIT|PKG_RETROARCH)\+?="([^"]*)"'
)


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
    if match and match.group(1).strip():
        return match.group(1)
    return "unknown"


def emulator_packages(repo):
    """Return the emulator packages that are built for DEVICE, sorted by name."""
    text = (repo / EMULATORS_FILE).read_text(errors="ignore")

    # Join lines that end with a backslash, so each list is on one line.
    text = text.replace("\\\n", " ")

    names = set()
    current_case = None
    for line in text.splitlines():
        stripped = line.strip()

        # Track which "case" block we are in, e.g. "H700|RK3326)".
        if stripped == "esac":
            current_case = None
            continue
        if stripped.endswith(")") and "=" not in stripped and " " not in stripped:
            current_case = stripped[:-1].split("|")
            continue

        match = LIST_ASSIGNMENT.search(line)
        if not match:
            continue

        # Inside a case block, only keep the blocks for our device.
        if current_case is not None and DEVICE not in current_case:
            continue

        for name in match.group(2).split():
            if not name.startswith("$"):
                names.add(name)

    return sorted(names)


def main():
    if len(sys.argv) < 2:
        print("Usage: licence_audit.py <repo folder> [<package> ...]")
        sys.exit(1)

    repo = Path(sys.argv[1]).expanduser()

    # Packages given on the command line, or every emulator built for the device.
    names = sys.argv[2:] or emulator_packages(repo)
    packages = index_packages(repo)

    for name in names:
        path = packages.get(name)
        if path is None:
            print(f"{name}: package not found")
            continue
        licence = read_field(path, "PKG_LICENSE")
        print(f"{name}: {licence}  ({path.relative_to(repo)})")

    print(f"\n{len(names)} packages")


if __name__ == "__main__":
    main()
    