#!/usr/bin/env python3
"""SkullOS ROM organiser.

Scans a ROM folder and works out which system each file belongs to.
Detection order: manual choice, folder name, file extension,
.cue sheet, .zip contents, disc signature.
"""

import argparse
import json
import sys
import zipfile
from pathlib import Path
import re

# Extensions that belong to exactly one system.
# Key: extension (lowercase, with the dot). Value: system id.
EXTENSION_TO_SYSTEM = {
    ".gb": "gb",
    ".gbc": "gbc",
    ".gba": "gba",
    ".sfc": "snes",
    ".smc": "snes",
    ".nes": "nes",
    ".md": "megadrive",
    ".gen": "megadrive",
    ".n64": "n64",
    ".z64": "n64",
    ".v64": "n64",
    ".nds": "nds",
}

# Files the organiser should never treat as games.
IGNORED_EXTENSIONS = {".txt", ".png", ".jpg", ".jpeg", ".srm", ".sav", ".state", ".xml"}

# Folder names that point to a system. Keys are written in "normalised" form:
# lowercase, letters and digits only (so "Game Boy Advance" becomes "gameboyadvance").
FOLDER_ALIASES = {
    "gb": "gb",
    "gameboy": "gb",
    "gbc": "gbc",
    "gameboycolor": "gbc",
    "gameboycolour": "gbc",
    "gba": "gba",
    "gameboyadvance": "gba",
    "advance": "gba",
    "snes": "snes",
    "supernintendo": "snes",
    "superfamicom": "snes",
    "sfc": "snes",
    "nes": "nes",
    "famicom": "nes",
    "nintendo": "nes",
    "megadrive": "megadrive",
    "genesis": "megadrive",
    "n64": "n64",
    "nintendo64": "n64",
    "nds": "nds",
    "ds": "nds",
    "psx": "psx",
    "ps1": "psx",
    "playstation": "psx",
    "segacd": "segacd",
    "megacd": "segacd",
    "saturn": "saturn",
    "segasaturn": "saturn",
}

# Disc image extensions shared by several systems.
DISC_EXTENSIONS = {".bin", ".iso", ".img"}

# Text that each system writes near the start of its discs.
# Order matters: the more specific signatures are checked first.
DISC_SIGNATURES = [
    (b"SEGADISCSYSTEM", "segacd"),
    (b"SEGA SEGASATURN", "saturn"),
    (b"PLAYSTATION", "psx"),
]

# How much of each disc to read. PS1 discs keep their signature in sector 16,
# which starts at byte 37,632 in raw .bin files, so 64 KB covers every case.
HEAD_SIZE = 64 * 1024

# Where the user's manual choices are saved, inside the ROM folder.
OVERRIDES_FILE = Path(".skullos") / "overrides.json"

# Every system id the organiser knows about, collected from the tables above.
KNOWN_SYSTEMS = (
    set(EXTENSION_TO_SYSTEM.values())
    | set(FOLDER_ALIASES.values())
    | {system for _, system in DISC_SIGNATURES}
)

# Matches tags like "(USA)", "(Rev 1)" or "[!]" in file names.
NAME_TAGS = re.compile(r"\s*[\(\[][^\)\]]*[\)\]]")

# Tags that must stay in the name, like "(Disc 1)", "(Disk 2 of 3)" or "(CD 1)".
DISC_TAG = re.compile(r"(disc|disk|cd)\s*\d+", re.IGNORECASE)


def detect_by_extension(path):
    """Return the system id for a file based on its extension, or None."""
    return EXTENSION_TO_SYSTEM.get(path.suffix.lower())


def normalise(text):
    """Lowercase and keep only letters and digits: 'Game Boy Advance' -> 'gameboyadvance'."""
    return "".join(char for char in text.lower() if char.isalnum())


def detect_folder_name(name):
    """Return the system id for a single folder name, or None."""
    # 1. The whole name, e.g. "Super Nintendo" -> "supernintendo"
    whole = normalise(name)
    if whole in FOLDER_ALIASES:
        return FOLDER_ALIASES[whole]

    # 2. Each word on its own, e.g. "My GBA" -> "my", "gba"
    for word in name.replace("_", " ").replace("-", " ").split():
        word = normalise(word)
        if word in FOLDER_ALIASES:
            return FOLDER_ALIASES[word]

    return None


def detect_by_folder(path, root):
    """Check the folders between root and the file, closest first."""
    folder = path.parent
    while folder != root:
        system = detect_folder_name(folder.name)
        if system:
            return system
        folder = folder.parent
    return None


def read_head(path, size=HEAD_SIZE):
    """Return the first bytes of a file, or empty bytes if it cannot be read."""
    try:
        with open(path, "rb") as file:
            return file.read(size)
    except OSError:
        return b""


def detect_by_content(path):
    """Look inside disc images for a known system signature."""
    if path.suffix.lower() not in DISC_EXTENSIONS:
        return None

    head = read_head(path)
    for signature, system in DISC_SIGNATURES:
        if signature in head:
            return system
    return None


def cue_track_files(cue_path):
    """Return the track files listed in a .cue sheet."""
    tracks = []
    try:
        text = cue_path.read_text(errors="ignore")
    except OSError:
        return tracks

    for line in text.splitlines():
        line = line.strip()
        if line.upper().startswith("FILE"):
            # Example line: FILE "Game (Track 1).bin" BINARY
            parts = line.split('"')
            if len(parts) >= 3:
                tracks.append(cue_path.parent / parts[1])
    return tracks


def detect_by_cue(path):
    """Read the tracks a .cue sheet points to and check their content."""
    if path.suffix.lower() != ".cue":
        return None

    for track in cue_track_files(path):
        system = detect_by_content(track)
        if system:
            return system
    return None


def detect_by_zip(path):
    """Look at the file names inside a .zip without extracting it."""
    if path.suffix.lower() != ".zip":
        return None

    try:
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
    except (OSError, zipfile.BadZipFile):
        return None

    for name in names:
        system = EXTENSION_TO_SYSTEM.get(Path(name).suffix.lower())
        if system:
            return system
    return None


def load_overrides(root):
    """Return the user's manual choices as a dict: relative path -> system id."""
    path = root / OVERRIDES_FILE
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        print(f"Warning: could not read {path}, ignoring manual choices")
        return {}


def save_overrides(root, overrides):
    """Write the user's manual choices to disk."""
    path = root / OVERRIDES_FILE
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(overrides, indent=2, sort_keys=True))


def set_override(root, relative_path, system):
    """Save the user's choice of system for one file."""
    if system not in KNOWN_SYSTEMS:
        print(f"Unknown system: {system}")
        print("Known systems: " + ", ".join(sorted(KNOWN_SYSTEMS)))
        sys.exit(1)

    if not (root / relative_path).is_file():
        print(f"File not found: {relative_path}")
        sys.exit(1)

    overrides = load_overrides(root)
    overrides[Path(relative_path).as_posix()] = system
    save_overrides(root, overrides)
    print(f"{relative_path} -> {system}")


def find_rom_files(root):
    """Yield every file under root that could be a game."""
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        # Skip hidden files and anything inside hidden folders, like .skullos
        if any(part.startswith(".") for part in path.relative_to(root).parts):
            continue
        if path.suffix.lower() in IGNORED_EXTENSIONS:
            continue
        yield path


def organise(root):
    """Return a dict: system id -> list of files. Unknown files go to 'unidentified'."""
    files = list(find_rom_files(root))
    overrides = load_overrides(root)

    # Tracks listed in a .cue belong to that game, so they are not listed on their own.
    tracks_in_cues = set()
    for path in files:
        if path.suffix.lower() == ".cue":
            for track in cue_track_files(path):
                tracks_in_cues.add(track.resolve())

    result = {}
    for path in files:
        if path.resolve() in tracks_in_cues:
            continue

        system = (
            overrides.get(path.relative_to(root).as_posix())
            or detect_by_folder(path, root)
            or detect_by_extension(path)
            or detect_by_cue(path)
            or detect_by_zip(path)
            or detect_by_content(path)
            or "unidentified"
        )
        result.setdefault(system, []).append(path)
    return result

def print_report(result, root):
    """Print the files grouped by system."""
    for system in sorted(result):
        files = result[system]
        print(f"{system} ({len(files)})")
        for path in files:
            print(f"  {path.relative_to(root)}")
def keep_disc_tags(match):
    """Used by clean_name: keep disc tags, remove every other tag."""
    tag = match.group(0)
    if DISC_TAG.search(tag):
        return tag
    return ""


def clean_name(stem):
    """Remove region and version tags but keep disc numbers.

    'Final Fantasy VII (USA) (Disc 1)' -> 'Final Fantasy VII (Disc 1)'
    """
    cleaned = NAME_TAGS.sub(keep_disc_tags, stem)
    cleaned = " ".join(cleaned.split())
    return cleaned or stem

def build_game_list(result, root):
    """Turn the result into one list of games, sorted by name."""
    games = []
    for system, files in result.items():
        for path in files:
            games.append({
                "name":clean_name(path.stem),
                "system": system,
                "path": path.relative_to(root).as_posix(),
            })
    games.sort(key=lambda game: game["name"].lower())
    return games

def print_json(result, root):
    """Print the result as JSON for the SkullOS interface."""
    counts = {system: len(files) for system, files in sorted(result.items())}
    data = {
        "systems": counts,
        "games": build_game_list(result, root),
    }
    print(json.dumps(data, indent=2))

def main():
    parser = argparse.ArgumentParser(description="SkullOS ROM organiser")
    parser.add_argument("roms", help="folder that holds the ROMs")
    parser.add_argument(
        "--set",
        nargs=2,
        metavar=("FILE", "SYSTEM"),
        help="choose the system for a file (path relative to the ROM folder)",
    )
    parser.add_argument(
        "--unidentified",
        action="store_true",
        help="only list files without a system",
    )
    
    parser.add_argument(
    "--json",
    action="store_true",
    help="print the reult as JSON for the interface",
    )
    
    args = parser.parse_args()

    root = Path(args.roms).expanduser()
    if not root.is_dir():
        print(f"Not a folder: {root}")
        sys.exit(1)

    if args.set:
        file_name, system = args.set
        set_override(root, file_name, system)
        return

    result = organise(root)
    if args.unidentified:
        result = {"unidentified": result.get("unidentified", [])}
    if args.json:
        print_json(result, root)
    else:
        print_report(result, root)

if __name__ == "__main__":
    main()