# Licence audit

Emulator packages built for the RK3326: 145.

Licences come from each `package.mk` file, unless marked as checked.
Checked licences were compared with the original project.

| Group | Packages | Meaning |
| --- | --- | --- |
| Restricted | 19 | Proprietary, or commercial use is not allowed. |
| To check | 2 | Licence missing, unusual or not recognised by the script. |
| Copyleft | 98 | Free software. Source code must be offered when it is distributed. |
| Permissive | 26 | Free software. Copyright notices must be kept. |

| Decision | Packages |
| --- | --- |
| keep | 137 |
| replace | 0 |
| remove | 8 |
| pending | 0 |

## Restricted

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| drastic-sa | proprietary | yes | remove | Closed source; Nintendo DS is not included in SkullOS | unknown |
| duckstation-sa | CC-BY-NC-ND-4.0 and PolyForm-Strict-1.0.0 | yes | remove | Some files cannot be redistributed; pcsx_rearmed-lr covers the PS1 | [link](https://github.com/stenzek/duckstation) |
| fbalpha2012-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/fbalpha2012) |
| fbalpha2019-lr | Non-commercial | yes | keep | Allowed in a non-commercial project; no donations | [link](https://github.com/libretro/fbalpha) |
| fbneo-lr | Non-commercial | yes | keep | Allowed in a non-commercial project; no donations | [link](https://github.com/libretro/FBNeo) |
| fmsx-lr | Non-commercial | yes | keep | Allowed with credit; the author asks to be contacted about ports | [link](https://github.com/libretro/fmsx-libretro) |
| genesis-plus-gx-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/Genesis-Plus-GX) |
| genesis-plus-gx-wide-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/Genesis-Plus-GX-Wide) |
| mame2003-plus-lr | MAME (non-commercial) | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/mame2003-plus-libretro) |
| mame2010-lr | MAME (non-commercial) | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/mame2010-libretro) |
| mame2015-lr | MAME (non-commercial) | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/mame2015-libretro) |
| mu-lr | CC-BY-NC-3.0 | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/Mu) |
| opera-lr | FreeDO (LGPL with non-commercial terms) | yes | keep | Allowed in a non-commercial project, with credits | [link](https://github.com/libretro/opera-libretro) |
| pico-8 | proprietary | yes | keep | Only a launch script is included; the user adds their own copy | unknown |
| picodrive-lr | MAME (non-commercial) | yes | keep | Allowed in a non-commercial project | [link](https://github.com/irixxxx/picodrive) |
| snes9x-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/snes9x) |
| snes9x2002-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/snes9x2002) |
| snes9x2010-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/libretro/snes9x2010) |
| supersnes9x-lr | Non-commercial | yes | keep | Allowed in a non-commercial project | [link](https://github.com/shanytc/snes9x) |

## To check

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| retropie-shaders | Mixed, set per file | yes | keep | Allowed in a non-commercial project; keep the notices in each file | [link](https://github.com/RetroPie/common-shaders) |
| slang-shaders | Mixed, set per file | yes | keep | Allowed in a non-commercial project; keep the notices in each file | [link](https://github.com/libretro/slang-shaders) |

## Copyleft

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| 81-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/81-libretro) |
| a5200-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/a5200) |
| amiberry | GPL-3.0-or-later | no | keep |  | [link](https://github.com/midwan/amiberry) |
| arduous-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/arduous) |
| armgba-lr | GPLv2 | no | keep |  | [link](https://github.com/MagnominusGit/armGBA) |
| atari800-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/libretro-atari800) |
| b2-lr | GPL-3.0-only | no | keep |  | [link](https://github.com/zoltanvb/b2-libretro) |
| beetle-gba-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-gba-libretro) |
| beetle-lynx-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-lynx-libretro) |
| beetle-ngp-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-ngp-libretro) |
| beetle-pce-fast-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-pce-fast-libretro) |
| beetle-pce-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-pce-libretro) |
| beetle-pcfx-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-pcfx-libretro) |
| beetle-supafaust-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/supafaust) |
| beetle-supergrafx-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-supergrafx-libretro) |
| beetle-vb-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-vb-libretro) |
| beetle-wswan-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/beetle-wswan-libretro) |
| bluemsx-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/blueMSX-libretro) |
| bsnes-mercury-balanced-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/bsnes-mercury) |
| bsnes2014-balanced-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/bsnes2014) |
| cap32-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/libretro-cap32) |
| daphne-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/daphne) |
| desmume-lr | GPL-2.0-or-later | no | remove | Nintendo DS is not included in SkullOS | [link](https://github.com/libretro/desmume) |
| dosbox-core-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/realnc/dosbox-core) |
| dosbox-pure-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/schellingb/dosbox-pure) |
| doublecherrygb-lr | AGPL-2.0-or-later | no | keep |  | [link](https://github.com/TimOelrichs/doublecherryGB-libretro) |
| dsperate-sa | GPL-3.0-or-later | no | remove | Nintendo DS is not included in SkullOS | [link](https://github.com/beebono/DSperate) |
| easyrpg-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/easyrpg/player) |
| emuscv-lr | GPL-3.0-or-later | no | keep |  | [link](https://gitlab.com/MaaaX-EmuSCV/libretro-emuscv) |
| fceumm-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/libretro-fceumm) |
| flycast-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/flyinghead/flycast) |
| flycast-sa | GPL-2.0-or-later | no | keep |  | [link](https://github.com/flyinghead/flycast) |
| flycast2021-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/metallic77/flycast) |
| freeintv-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/FreeIntv) |
| freej2me-lr | GPL-3.0 | yes | keep | Open source | [link](https://github.com/TASEmulators/freej2me-plus) |
| fuse-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/fuse-libretro) |
| gambatte-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/gambatte-libretro) |
| gearboy-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/drhelius/Gearboy) |
| gearcoleco-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/drhelius/Gearcoleco) |
| geargrafx-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/drhelius/Geargrafx) |
| gearlynx-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/drhelius/Gearlynx) |
| gearsystem-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/drhelius/Gearsystem) |
| gpsp-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/gpsp) |
| gzdoom-sa | GPL-3.0-or-later | no | keep |  | [link](https://github.com/ZDoom/gzdoom) |
| hatari-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/hatari) |
| hatarisa | GPL-2.0-or-later | no | keep |  | [link](https://github.com/hatari/hatari) |
| hypseus-singe | GPL-3.0-or-later | no | keep |  | [link](https://github.com/DirtBagXon/hypseus-singe) |
| idtech-lr | GPL-2.0-or-late | no | keep |  | [link](https://rocknix.org) |
| libretro-database | CC-BY-SA-4.0 | yes | keep | Open licence, with credit | [link](https://github.com/libretro/libretro-database) |
| mame-lr | GPL-2.0 | yes | keep | Open source | [link](https://github.com/libretro/mame) |
| mednafen | GPL-2.0-or-later | no | keep |  | [link](https://mednafen.github.io/) |
| melonds-ds-lr | GPL-3.0-or-later | no | remove | Nintendo DS is not included in SkullOS | [link](https://github.com/JesseTG/melonds-ds) |
| melonds-lr | GPL-3.0-or-later | no | remove | Nintendo DS is not included in SkullOS | [link](https://github.com/libretro/melonDS) |
| mesen-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/Mesen) |
| mesen-s-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/Mesen-S) |
| mgba-lr | MPL-2.0 | no | keep |  | [link](https://github.com/libretro/mgba) |
| minivmac-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/libretro-minivmac) |
| moonlight | GPLv3 | no | remove | Not needed for emulation; see REMOVALS.md | [link](https://github.com/moonlight-stream/moonlight-) |
| mupen64plus-nx-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/mupen64plus-libretro-nx) |
| mupen64plus-sa | GPL-2.0-or-later | no | keep |  | [link](https://mupen64plus.org/) |
| neocd_lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/neocd_libretro) |
| nestopia-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/nestopia) |
| parallel-n64-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/parallel-n64) |
| pcsx_rearmed-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/pcsx_rearmed) |
| pokemini-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/pokemini) |
| ppsspp-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/hrydgard/ppsspp) |
| ppsspp-sa | GPL-2.0-or-later | no | keep |  | [link](https://github.com/hrydgard/ppsspp) |
| prboom-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/libretro-prboom) |
| prosystem-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/prosystem-libretro) |
| puae-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/libretro-uae) |
| puae2021-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/libretro-uae) |
| px68k-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/px68k-libretro) |
| quicknes-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/QuickNES_Core) |
| race-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/RACE) |
| retroarch | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/RetroArch) |
| retroarch-assets | GPL | no | keep |  | [link](https://github.com/libretro/retroarch-assets) |
| retroarch-joypads | GPL | no | keep |  | [link](https://github.com/libretro/retroarch-joypad-autoconfig) |
| retroarch-overlays | GPL | no | keep |  | [link](https://github.com/libretro/common-overlays) |
| same_cdi-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/same_cdi) |
| scummvm-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/scummvm) |
| scummvm-sa | GPL-3.0-or-later | no | keep |  | [link](https://github.com/scummvm/scummvm) |
| smsplus-gx-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/smsplus-gx) |
| snes9x2005_plus-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/snes9x2005) |
| stella-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/stella-emu/stella) |
| swanstation-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/swanstation) |
| tgbdual-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/tgbdual-libretro) |
| theodore-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/Zlika/theodore) |
| touchhle-sa | MPL-2.0 | no | keep |  | [link](https://github.com/touchHLE/touchHLE) |
| uae4arm-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/Chips-fr/uae4arm-rpi) |
| vba-next-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/vba-next) |
| vbam-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/vbam-libretro) |
| vecx-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/libretro-vecx) |
| vice-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/vice-libretro) |
| vice-sa | GPL-2.0-or-later | no | keep |  | [link](https://sourceforge.net/projects/vice-emu) |
| virtualjaguar-lr | GPL-3.0-or-later | no | keep |  | [link](https://github.com/libretro/virtualjaguar-libretro) |
| yabadabadoo-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/ProRapSuperstarOriginalMaster/Yabadabadoo) |
| yabasanshiro-lr | GPL-2.0-or-later | no | keep |  | [link](https://github.com/libretro/yabause) |
| yabasanshiro-pirry-sa | GPL-2.0-or-later | no | keep |  | [link](https://github.com/pirrypirrypirry/yabasanshiro-pirry) |

## Permissive

| Package | Licence | Checked | Decision | Reason | Source |
| --- | --- | --- | --- | --- | --- |
| bk-lr | HPND | no | keep |  | [link](https://github.com/libretro/bk-emulator) |
| box64 | MIT | no | keep |  | [link](https://github.com/ptitSeb/box64) |
| box86 | MIT | no | keep |  | [link](https://github.com/ptitSeb/box86) |
| core-info | MIT | no | keep |  | [link](https://github.com/libretro/libretro-core-info) |
| crocods-lr | MIT | no | keep |  | [link](https://github.com/libretro/libretro-crocods) |
| fake08-lr | MIT | no | keep |  | [link](https://github.com/jtothebell/fake-08) |
| geolith-lr | BSD-3-Clause | no | keep |  | [link](https://github.com/libretro/geolith-libretro) |
| gw-lr | Zlib | no | keep |  | [link](https://github.com/libretro/gw-libretro) |
| handy-lr | Zlib | no | keep |  | [link](https://github.com/libretro/libretro-handy) |
| jaxe-lr | MIT | no | keep |  | [link](https://github.com/kurtjd/jaxe) |
| mojozork-lr | Zlib | no | keep |  | [link](https://github.com/icculus/mojozork) |
| np2kai-lr | MIT | no | keep |  | [link](https://github.com/AZO234/NP2kai) |
| o2em-lr | Artistic-2.0 | no | keep |  | [link](https://github.com/libretro/libretro-o2em) |
| openbor | BSD-3-Clause | yes | keep | Open source | [link](https://github.com/DCurrent/openbor) |
| portmaster | MIT | no | remove | Not needed for emulation; see REMOVALS.md | [link](https://github.com/PortsMaster/PortMaster-GUI) |
| potator-lr | Unlicense | no | keep |  | [link](https://github.com/libretro/potator) |
| quasi88-lr | BSD-3-Clause | no | keep |  | [link](https://github.com/libretro/quasi88-libretro) |
| sameboy-lr | MIT | no | keep |  | [link](https://github.com/libretro/SameBoy) |
| sameduck-lr | MIT | no | keep |  | [link](https://github.com/LIJI32/SameBoy) |
| skyemu-lr | MIT | no | keep |  | [link](https://github.com/skylersaleh/SkyEmu) |
| tic80-lr | MIT | no | keep |  | [link](https://github.com/nesbox/TIC-80) |
| uzem-lr | MIT | no | keep |  | [link](https://github.com/libretro/libretro-uzem) |
| vircon32-lr | BSD-3-Clause | no | keep |  | [link](https://github.com/vircon32/vircon32-libretro) |
| wasm4-lr | ISC | no | keep |  | [link](https://github.com/aduros/wasm4) |
| wine | MIT | no | keep |  | [link](https://github.com/Kron4ek/Wine-Builds) |
| xmil-lr | BSD-3-Clause | no | keep |  | [link](https://github.com/libretro/xmil-libretro) |
