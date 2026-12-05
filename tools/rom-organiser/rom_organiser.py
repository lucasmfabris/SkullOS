"SkullOS ROM Organizer "
"Scans a ROM folder and works out which system each file belongs to."


"1 - detection by file ext only."


import sys
from pathlib import Path

#   Extensions that belong to exactly one system
# Key: extension (lowercase, with the dot). Value system id.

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
IGNORED_EXTENSIONS = { ".txt", ".png", ".jpeg", ".srm", ".sav", ".state", ".xml"}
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



def detect_by_extension(path):
    """Return the system id for a file based on its extensions, or none."""
    return EXTENSION_TO_SYSTEM.get(path.suffix.lower())

def normalise(text):
    """ Lowercase and keep only letters and digits: 'Game Boy Advance' -> 'gameboyadvance'."""
    return "".join(char for char in text.lower() if char.isalnum())

def detect_folder_name(name):
    """Return the system id for a single folder name, or None."""
    # "Super Nintendo" -> "supernintendo"
    whole = normalise(name)
    if whole in FOLDER_ALIASES:
        return FOLDER_ALIASES[whole]

   # "My GBA" -> "my", "gba"
    for word in name.replace("_", " ").replace("_", " ").split():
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
    """Look inside disc images for a Known system signature."""
    if path.suffix.lower() not in DISC_SIGNATURES:
        return None

    head = read_head(path)
    for signature, system in DISC_SIGNATURES:
        if signature in head:
            return system
    return None
    
       


def find_rom_files(root):
    """Return the system if for a file based on its extension, or None."""
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if path.name.startswith("."):
            continue
        if path.suffix.lower() in IGNORED_EXTENSIONS:
            continue
        yield path

def organise(root):
    """Return a dict: system id -> list of files. Unknown files go to 'unidentified'."""
    result = {}
    for path in find_rom_files(root):
        system = (
            detect_by_folder(path, root)
            or detect_by_extension(path)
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
            print(f" {path.relative_to(root)}")

def main():
    if len(sys.argv) != 2:
        print("Usage: rom_organiser.py <roms folder>")
        sys.exist(1)

    root = Path(sys.argv[1]).expanduser()
    if not root.is_dir():
       print(f'Not a folder: {root}')
       sys.exit(1)

    print_report(organise(root), root)


if __name__ == "__main__":
    main()



