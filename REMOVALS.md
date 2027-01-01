# Removal map

Packages and services from ROCKNIX that SkullOS removes or changes.
Each change lives in its own branch until it has been built and tested on the R36S.

## Systems

SkullOS emulates five systems. Everything else was removed from the build.

| System | Default core | Other cores |
| --- | --- | --- |
| Game Boy | gambatte | mgba, skyemu |
| Game Boy Color | gambatte | mgba, skyemu |
| Game Boy Advance | mgba | gpsp, skyemu |
| Super Nintendo | snes9x | snes9x2005_plus |
| PlayStation | pcsx_rearmed32 | pcsx_rearmed |

## Changes

| Feature | File where it is included | Change | Branch | Tested |
| --- | --- | --- | --- | --- |
| All other emulators and systems | `projects/ROCKNIX/packages/virtual/emulators/package.mk` | Removed | `five-systems` | No |
| PortMaster, Moonlight, Wine, box64, box86 | `projects/ROCKNIX/packages/virtual/emulators/package.mk` | Removed | `five-systems` | No |
| PortMaster shortcut | `projects/ROCKNIX/packages/misc/modules/sources/` | Removed | `five-systems` | No |
| Music player (gmu), m8c | `projects/ROCKNIX/packages/virtual/image/package.mk` | Removed | `five-systems` | No |
| ZeroTier | `distributions/ROCKNIX/options` | Disabled | `retro-theme` | No |
| ROCKNIX update check and usage statistics | `projects/ROCKNIX/packages/rocknix/` | Removed | `retro-theme` | No |
| Achievement sounds taken from games | `projects/ROCKNIX/packages/emulators/libretro/retroarch/` | Removed | `retro-theme` | No |
| Screen borders with game artwork | `projects/ROCKNIX/packages/emulators/libretro/retroarch/retroarch-overlays/` | Removed | `retro-theme` | No |
| Shaders without a clear licence | `projects/ROCKNIX/packages/emulators/libretro/glsl-shaders/shaders.list` | Removed, 28 kept | `retro-theme` | No |
| Batocera logos | `projects/ROCKNIX/packages/ui/emulationstation/package.mk` | Removed | `retro-theme` | No |
| ESP8089 and extra Realtek and Cirrus firmware | `projects/ROCKNIX/packages/linux-firmware/kernel-firmware/` | Removed | `retro-theme` | No |
| Name, links and version text | `distributions/ROCKNIX/options` | Changed to SkullOS | `retro-theme` | No |
| HTTP server, ZeroTier, WireGuard | `distributions/ROCKNIX/options` | Disabled | `remove-network-services` | No |
| Samba client | `distributions/ROCKNIX/options` | Enabled | `remove-network-services` | No |

## Why

| Feature | Why |
| --- | --- |
| Other systems | SkullOS targets five systems only |
| DuckStation | Its licence does not allow some files to be redistributed. PlayStation 1 games run on PCSX ReARMed |
| box64, box86, Wine | Only useful for PC software, which SkullOS does not run |
| ZeroTier | Its licence (BSL) limits how it may be used |
| ROCKNIX updates and statistics | They would install ROCKNIX over SkullOS, and send data to the ROCKNIX servers |
| Sounds, borders, logos, shaders | Copyrighted material, or no licence that allows redistribution |
| Extra firmware | No licence was found for these files. Bluetooth adapters with the RTL8723DS, RTL8723FU and RTL8852BS chips stop working; the R36S and the H700 consoles do not have them |

The full licence report is in [`tools/licence-audit/LICENCES.md`](tools/licence-audit/LICENCES.md).

## Kept on purpose

| Feature | Why |
| --- | --- |
| Wi-Fi and Bluetooth | Needed for controllers and file transfer |
| Samba server and SFTP | Send ROMs and files from a computer |
| ffmpeg, vlc, mpv | May be used by emulators or the interface; to be checked after the first build |
| Scraper | Downloads game artwork when Wi-Fi is on; to be reviewed after the first build |
