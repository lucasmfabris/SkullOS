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
| HTTP server, ZeroTier, WireGuard | `distributions/ROCKNIX/options` | Disabled | `remove-network-services` | No |
| Samba client | `distributions/ROCKNIX/options` | Enabled | `remove-network-services` | No |

## Why

| Feature | Why |
| --- | --- |
| Other systems | SkullOS targets five systems only |
| DuckStation | Its licence does not allow some files to be redistributed. PlayStation 1 games run on PCSX ReARMed |
| box64, box86, Wine | Only useful for PC software, which SkullOS does not run |

The full licence report is in [`tools/licence-audit/LICENCES.md`](tools/licence-audit/LICENCES.md).

## Kept on purpose

| Feature | Why |
| --- | --- |
| Wi-Fi and Bluetooth | Needed for controllers and file transfer |
| Samba server and SFTP | Send ROMs and files from a computer |
| ffmpeg, vlc, mpv | May be used by emulators or the interface; to be checked after the first build |
| Scraper | Downloads game artwork when Wi-Fi is on; to be reviewed after the first build |
