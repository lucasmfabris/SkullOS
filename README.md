# SkullOS

A lightweight, emulation-only operating system for the R36S (RK3326) and the
Anbernic RG40XX H, RG35XX H and RG35XX SP (H700) handhelds, built as a study and
portfolio project.

## Goals

- Keep only what is needed to emulate games, plus Wi-Fi and Bluetooth
- Flash with Rufus or balenaEtcher, copy BIOS and ROMs, play
- Drop all ROMs in one folder or use your own folders

The notes of each [release](https://github.com/lucasmfabris/SkullOS/releases) say which consoles it was tested on.
The same image is meant for every original R36S board: the console asks its display for its ID when it starts.
If the screen stays black, hold VOLUME UP while switching on until the light turns green, then release it:
the console restarts with the next display of the list. Clones are not supported.
The R36S has no Wi-Fi of its own: plug a USB adapter into the OTG port.
The H700 version also has settings for the RG34XX SP and RG SP, which have a 720x480 screen. They are not tested.

## What is in this repository

| Path | What it is |
| --- | --- |
| [`tools/rom-organiser/`](tools/rom-organiser/) | Python tool that detects which system each ROM belongs to, with automated tests |
| [`tools/console-images/`](tools/console-images/) | Python tool that makes one ready-to-flash image per console, with automated tests |
| [`tools/licence-audit/`](tools/licence-audit/) | Python tool that reports the licence of the emulator packages in the RK3326 build |
| [`tools/licence-audit/LICENCES.md`](tools/licence-audit/LICENCES.md) | The licence report and the decision for each package |
| [`SOURCES.md`](SOURCES.md) | How the source code of an image is provided |
| [`REMOVALS.md`](REMOVALS.md) | Map of the ROCKNIX packages removed in SkullOS |
| `projects/ROCKNIX/` | Device and package definitions inherited from ROCKNIX |

## Download

Ready-to-flash images are in [Releases](https://github.com/lucasmfabris/SkullOS/releases), one per console.
The notes of each release say which image to use and how to flash it.

## Credits

SkullOS is a fork of [ROCKNIX](https://github.com/ROCKNIX/distribution),
which is itself a fork of JELOS. All credit to both teams.
This project is not affiliated with or endorsed by ROCKNIX or JELOS: please report problems with SkullOS
[here](https://github.com/lucasmfabris/SkullOS/issues), not to them.
Some internal names, such as the boot partition and the scripts, still say ROCKNIX.
See [README.ROCKNIX.md](README.ROCKNIX.md), [LICENSE.md](LICENSE.md) and the [licenses/](licenses/) folder for the original terms.

- Interface font: rainyhearts, by Camellina ([100% free](https://www.dafont.com/rainyhearts.font))
- Settings of the R36S displays: [stolen/r.nix-distribution](https://github.com/stolen/r.nix-distribution/releases/tag/panel_overlays),
  [opendtbvault](https://github.com/andr36oid/opendtbvault) and [dArkOSRE](https://github.com/southoz/dArkOSRE-R36)
- IDs of the R36S displays: [Gizlet OS](https://github.com/gizlet/os)
- RetroArch assets and overlays: [libretro](https://github.com/libretro), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Legal

No BIOS files, ROMs or game images are included in this repository or in the images.

SkullOS is free of charge and may not be sold: some components, such as Snes9x, are licensed for non-commercial use only.
Each component keeps its own licence. In an image, the licences are in `/usr/share/licenses`.
Every published image comes with its source code, see [SOURCES.md](SOURCES.md).

Game Boy, Super Nintendo and PlayStation are trademarks of their owners.
SkullOS is not affiliated with Nintendo or Sony.
