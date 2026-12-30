# Licence audit

Emulator packages built for the RK3326: 14.

Licences come from each `package.mk` file, unless marked as checked.
Checked licences were compared with the original project.

| Group | Packages | Meaning |
| --- | --- | --- |
| Restricted | 2 | Proprietary, or commercial use is not allowed. |
| To check | 2 | Licence missing, unusual or not recognised by the script. |
| Copyleft | 8 | Free software. Source code must be offered when it is distributed. |
| Permissive | 2 | Free software. Copyright notices must be kept. |

| Decision | Packages |
| --- | --- |
| keep | 14 |
| replace | 0 |
| remove | 0 |
| pending | 0 |

## Restricted

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| snes9x-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/snes9x) |
| snes9x2005_plus-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/snes9x2005) |

## To check

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| retroarch-assets | CC-BY-4.0 | yes | keep | Open licence, with credit | [link](https://github.com/libretro/retroarch-assets) |
| retroarch-overlays | CC-BY-4.0 | yes | keep | Open licence, with credit; the borders folder is left out because it shows game artwork | [link](https://github.com/libretro/common-overlays) |

## Copyleft

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| gambatte-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/gambatte-libretro) |
| glsl-shaders | GPL, MIT, ISC or public domain, set per file | yes | keep | Only the files in shaders.list are installed; each one states its licence | [link](https://github.com/libretro/glsl-shaders) |
| gpsp-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/gpsp) |
| libretro-database | CC-BY-SA-4.0 | yes | keep | Open licence, with credit | [link](https://github.com/libretro/libretro-database) |
| mgba-lr | MPL-2.0 | no | keep |  | [link](https://github.com/libretro/mgba) |
| pcsx_rearmed-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/pcsx_rearmed) |
| retroarch | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/RetroArch) |
| retroarch-joypads | GPL | no | keep |  | [link](https://github.com/libretro/retroarch-joypad-autoconfig) |

## Permissive

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| core-info | MIT | no | keep |  | [link](https://github.com/libretro/libretro-core-info) |
| skyemu-lr | MIT | no | keep |  | [link](https://github.com/skylersaleh/SkyEmu) |
