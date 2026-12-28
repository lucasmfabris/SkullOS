#!/usr/bin/env python3
"""SkullOS licence audit.

Reads the licence of each emulator package from its package.mk file.
With no package names, it audits every emulator built for the R36S.
The result is a text list, or a Markdown report with --markdown.
Licences checked by hand and decisions are read from decisions.json.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# The file that lists every emulator in the build.
EMULATORS_FILE = Path("projects/ROCKNIX/packages/virtual/emulators/package.mk")

# Licences checked by hand and what to do with each package.
DECISIONS_FILE = Path(__file__).with_name("decisions.json")
DECISIONS = ("keep", "replace", "remove", "pending")

# The R36S uses the RK3326 chip.
DEVICE = "RK3326"

# Lines like PKG_EMUS="a b c" or LIBRETRO_CORES+=" d e".
LIST_ASSIGNMENT = re.compile(
    r'(PKG_EMUS|LIBRETRO_CORES|EMUS_32BIT|PKG_RETROARCH)\+?="([^"]*)"'
)

RESTRICTED = "Restricted"
TO_CHECK = "To check"
COPYLEFT = "Copyleft"
PERMISSIVE = "Permissive"

# Report sections, in the order they are shown.
GROUPS = {
    RESTRICTED: "Proprietary, or commercial use is not allowed.",
    TO_CHECK: "Licence missing, unusual or not recognised by the script.",
    COPYLEFT: "Free software. Source code must be offered when it is distributed.",
    PERMISSIVE: "Free software. Copyright notices must be kept.",
}

# Text to look for in a licence name. The first rule that matches wins.
RULES = [
    ("additional", TO_CHECK),
    ("non-commercial", RESTRICTED),
    ("proprietary", RESTRICTED),
    ("-nc", RESTRICTED),
    ("cc-by-sa", COPYLEFT),
    ("gpl", COPYLEFT),
    ("mpl", COPYLEFT),
    ("mit", PERMISSIVE),
    ("bsd", PERMISSIVE),
    ("isc", PERMISSIVE),
    ("zlib", PERMISSIVE),
    ("hpnd", PERMISSIVE),
    ("artistic", PERMISSIVE),
    ("unlicense", PERMISSIVE),
]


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


def licence_group(licence):
    """Return the report section for a licence name."""
    text = licence.lower()
    for keyword, group in RULES:
        if keyword in text:
            return group
    return TO_CHECK


def load_decisions():
    """Return {package name: decision entry}, stopping on an invalid decision."""
    entries = json.loads(DECISIONS_FILE.read_text(encoding="utf-8"))
    for name, entry in entries.items():
        if entry["decision"] not in DECISIONS:
            sys.exit(f"{DECISIONS_FILE.name}: invalid decision for {name}")
    return entries


def default_decision(group):
    """Open source packages are kept; the others wait for a decision."""
    return "keep" if group in (COPYLEFT, PERMISSIVE) else "pending"


def audit(repo, names):
    """Return one dictionary per package with its licence, group and decision."""
    packages = index_packages(repo)
    decisions = load_decisions()
    rows = []
    for name in names:
        path = packages.get(name)
        if path is None:
            licence, site, file = "package not found", "unknown", None
        else:
            licence = read_field(path, "PKG_LICENSE")
            site = read_field(path, "PKG_SITE")
            file = path.relative_to(repo).as_posix()

        # A licence checked by hand replaces the one declared in package.mk.
        entry = decisions.get(name, {})
        checked = "licence" in entry
        licence = entry.get("licence", licence)
        group = licence_group(licence)
        rows.append({
            "name": name,
            "licence": licence,
            "checked": checked,
            "group": group,
            "decision": entry.get("decision", default_decision(group)),
            "reason": entry.get("reason", ""),
            "site": site,
            "file": file,
        })
    return rows


def print_text(rows):
    """Print one line per package."""
    for row in rows:
        location = f"  ({row['file']})" if row["file"] else ""
        print(f"{row['name']}: {row['licence']}{location}")
    print(f"\n{len(rows)} packages")


def print_markdown(rows):
    """Print a Markdown report with a summary and one table per group."""
    print("# Licence audit\n")
    print(f"Emulator packages built for the {DEVICE}: {len(rows)}.\n")
    print("Licences come from each `package.mk` file, unless marked as checked.")
    print("Checked licences were compared with the original project.\n")

    print("| Group | Packages | Meaning |")
    print("| --- | --- | --- |")
    for group, meaning in GROUPS.items():
        count = sum(1 for row in rows if row["group"] == group)
        print(f"| {group} | {count} | {meaning} |")

    print("\n| Decision | Packages |")
    print("| --- | --- |")
    for decision in DECISIONS:
        count = sum(1 for row in rows if row["decision"] == decision)
        print(f"| {decision} | {count} |")

    for group in GROUPS:
        members = [row for row in rows if row["group"] == group]
        if not members:
            continue
        print(f"\n## {group}\n")
        print("| Package | Licence | Checked | Decision | Reason | Source |")
        print("| --- | --- | --- | --- | --- | --- |")
        for row in members:
            site = row["site"]
            source = f"[link]({site})" if site.startswith("http") else "unknown"
            checked = "yes" if row["checked"] else "no"
            print(
                f"| {row['name']} | {row['licence']} | {checked} "
                f"| {row['decision']} | {row['reason']} | {source} |"
            )


def main():
    parser = argparse.ArgumentParser(description="SkullOS licence audit")
    parser.add_argument("repo", type=Path, help="repository folder")
    parser.add_argument("packages", nargs="*", help="packages to audit (default: all)")
    parser.add_argument("--markdown", action="store_true", help="print a Markdown report")
    args = parser.parse_args()

    repo = args.repo.expanduser()
    # Packages given on the command line, or every emulator built for the device.
    names = args.packages or emulator_packages(repo)
    rows = audit(repo, names)

    if args.markdown:
        print_markdown(rows)
    else:
        print_text(rows)


if __name__ == "__main__":
    main()