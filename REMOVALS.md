# Removal map

Packages and services from ROCKNIX that SkullOS removes or changes.
Each change lives in its own branch until it has been built and tested on the R36S.

| Feature | File where it is included | Line | Change | Branch | Tested |
| --- | --- | --- | --- | --- | --- |
| Nintendo DS and DSiWare | `projects/ROCKNIX/packages/virtual/emulators/package.mk` | 24, 34, 40, 42, 952-1036 | Removed | `remove-nds-duckstation` | No |
| DuckStation | `projects/ROCKNIX/packages/virtual/emulators/package.mk` | 11, 1173 | Removed | `remove-nds-duckstation` | No |
| PortMaster | `projects/ROCKNIX/packages/virtual/emulators/package.mk` | 34, 1662-1664 | Removed from the build, menu entry still to be removed | `remove-portmaster` | No |
| Moonlight | `projects/ROCKNIX/packages/virtual/emulators/package.mk` | 11, 1685-1687 | Removed | `remove-moonlight` | No |
| Music player (gmu), m8c | `projects/ROCKNIX/packages/virtual/image/package.mk` | ~26 | Removed | `remove-music-player` | No |
| HTTP server, ZeroTier, WireGuard | `distributions/ROCKNIX/options` | ~90-99 | Disabled | `remove-network-services` | No |
| Samba client | `distributions/ROCKNIX/options` | ~81 | Enabled | `remove-network-services` | No |
| Extra themes | `projects/ROCKNIX/packages/virtual/es-themes/package.mk` | - | Nothing to remove (one theme only) | - | - |

Line numbers refer to the `r36-lite` branch, before the removals.

## Why these emulators

| Feature | Why |
| --- | --- |
| Nintendo DS and DSiWare | Not a target system for SkullOS. Removes DraStic, DSperate, melonDS, melonDS DS and DeSmuME |
| DuckStation | Its licence does not allow some files to be redistributed. PlayStation 1 games still run on PCSX ReARMed |

The full licence report is in [`tools/licence-audit/LICENCES.md`](tools/licence-audit/LICENCES.md).

## Kept on purpose

| Feature | Why |
| --- | --- |
| Wi-Fi and Bluetooth | Needed for controllers and file transfer |
| Samba server and SFTP | Send ROMs and files from a computer |
| SkyEmu | Also runs Game Boy and Game Boy Advance games |
| ffmpeg, vlc, mpv | May be used by emulators or the interface; to be checked after the first build |
| Scraper | Downloads game artwork when Wi-Fi is on; to be reviewed after the first build |
| box64 | Used to run some PC software; MIT licence; to be reviewed after the first build |
