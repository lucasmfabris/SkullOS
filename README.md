# SkullOS

A lightweight, emulation-only operating system for the R36S handheld (RK3326),
built as a study and portfolio project.

## Goals

- Keep only what is needed to emulate games, plus Wi-Fi and Bluetooth
- Flash with balenaEtcher, copy BIOS and ROMs, play
- Drop all ROMs in one folder or use your own folders

Early development. No image has been built yet. Not distributed.

## What is in this repository

| Path | What it is |
| --- | --- |
| [`tools/rom-organiser/`](tools/rom-organiser/) | Python tool that detects which system each ROM belongs to, with automated tests |
| [`tools/licence-audit/`](tools/licence-audit/) | Python tool that reports the licence of the 145 emulator packages in the RK3326 build |
| [`tools/licence-audit/LICENCES.md`](tools/licence-audit/LICENCES.md) | The licence report and the decision for each package |
| [`REMOVALS.md`](REMOVALS.md) | Map of the ROCKNIX packages removed in SkullOS |
| `projects/ROCKNIX/` | Device and package definitions inherited from ROCKNIX |

## Credits

SkullOS is a fork of [ROCKNIX](https://github.com/ROCKNIX/distribution),
which is itself a fork of JELOS. All credit to both teams.
This project is not endorsed by ROCKNIX or JELOS.
See [README.ROCKNIX.md](README.ROCKNIX.md), [LICENSE.md](LICENSE.md) and the [licenses/](licenses/) folder for the original terms.

## Legal

No BIOS files, ROMs or game images are included in this repository.
