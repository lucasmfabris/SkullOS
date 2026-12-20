# SkullOS ROM organiser

Works out which system each ROM file belongs to, so users can either drop
every ROM into one folder or organise them into their own folders.
The SkullOS interface reads the result as JSON and shows games by system,
with an optional "All games" list.

## How a system is detected

Each file goes through these checks in order. The first one that answers wins.

1. **Manual choice** saved by the user (`.skullos/overrides.json`)
2. **Folder name**, e.g. `Super Nintendo/`, `My GBA/`
3. **File extension**, when it belongs to one system only (`.gba`, `.sfc`, ...)
4. **.cue sheet**: reads the disc track it points to
5. **.zip archive**: looks at the file names inside, without extracting
6. **Disc signature**: reads the first 64 KB of `.bin`, `.iso` and `.img` files

Files that no check can identify are listed as `unidentified`.
Tracks listed in a `.cue` sheet are hidden, so multi-track games appear once.

## Usage

```
python3 rom_organiser.py <roms folder>                          # text report
python3 rom_organiser.py <roms folder> --json                   # JSON for the interface
python3 rom_organiser.py <roms folder> --unidentified           # only unknown files
python3 rom_organiser.py <roms folder> --set "<file>" <system>  # manual choice
```

## JSON output

```json
{
  "systems": { "gba": 1, "psx": 1 },
  "games": [
    { "name": "Example Game", "system": "gba", "path": "_all/Example Game (USA).gba" },
    { "name": "Disc Game (Disc 1)", "system": "psx", "path": "PS1/Disc Game (Disc 1).cue" }
  ]
}
```

- `systems`: number of games per system, used to build the menu.
- `games`: every game, sorted by name. Region and version tags like `(USA)`
  or `[!]` are removed from `name`; disc numbers like `(Disc 1)` are kept.

## Tests

```
python3 -m unittest discover -s tools/rom-organiser -v
```

The tests create a temporary ROM folder with sample files, so no real ROMs
are needed. All file names in the tests are examples only.