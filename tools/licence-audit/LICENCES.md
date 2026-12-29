# Licence audit

Emulator packages built for the RK3326: 15.

Licences come from each `package.mk` file, unless marked as checked.
Checked licences were compared with the original project.

| Group | Packages | Meaning |
| --- | --- | --- |
| Restricted | 1 | Proprietary, or commercial use is not allowed. |
| To check | 2 | Licence missing, unusual or not recognised by the script. |
| Copyleft | 10 | Free software. Source code must be offered when it is distributed. |
| Permissive | 2 | Free software. Copyright notices must be kept. |

| Decision | Packages |
| --- | --- |
| keep | 15 |
| replace | 0 |
| remove | 0 |
| pending | 0 |

## Restricted

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| snes9x-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/snes9x) |

## To check

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| retropie-shaders | Mixed, set per file | yes | keep | Allowed in a non-commercial project; keep the notices in each file | [link](https://github.com/RetroPie/common-shaders) |
| slang-shaders | Mixed, set per file | yes | keep | Allowed in a non-commercial project; keep the notices in each file | [link](https://github.com/libretro/slang-shaders) |

## Copyleft

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| gambatte-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/gambatte-libretro) |
| gpsp-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/gpsp) |
| libretro-database | CC-BY-SA-4.0 | yes | keep | Open licence, with credit | [link](https://github.com/libretro/libretro-database) |
| mgba-lr | MPL-2.0 | no | keep |  | [link](https://github.com/libretro/mgba) |
| pcsx_rearmed-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/pcsx_rearmed) |
| retroarch | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/RetroArch) |
| retroarch-assets | GPL | no | keep |  | [link](https://github.com/libretro/retroarch-assets) |
| retroarch-joypads | GPL | no | keep |  | [link](https://github.com/libretro/retroarch-joypad-autoconfig) |
| retroarch-overlays | GPL | no | keep |  | [link](https://github.com/libretro/common-overlays) |
| snes9x2005_plus-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/snes9x2005) |

## Permissive

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| core-info | MIT | no | keep |  | [link](https://github.com/libretro/libretro-core-info) |
| skyemu-lr | MIT | no | keep |  | [link](https://github.com/skylersaleh/SkyEmu) |
