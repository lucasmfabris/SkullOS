# Removal map

Packages and services from ROCKNIX that SkullOS removes or changes.
Each change lives in its own branch until it has been built and tested on the R36S.

| Feature | File where it is included | Line | Change | Branch | Tested |
| --- | --- | --- | --- | --- | --- |
| PortMaster | `projects/ROCKNIX/packages/virtual/emulators/package.mk` | ~34, ~1663 | Removed | `remove-portmaster` | No |
| Moonlight | `projects/ROCKNIX/packages/virtual/emulators/package.mk` | ~11, ~1685 | Removed | `remove-moonlight` | No |
| Music player (gmu), m8c | `projects/ROCKNIX/packages/virtual/image/package.mk` | ~26 | Removed | `remove-music-player` | No |
| HTTP server, ZeroTier, WireGuard | `distributions/ROCKNIX/options` | ~90–99 | Disabled | `remove-network-services` | No |
| Samba client | `distributions/ROCKNIX/options` | ~81 | Enabled | `remove-network-services` | No |
| Extra themes | `projects/ROCKNIX/packages/virtual/es-themes/package.mk` | — | Nothing to remove (one theme only) | — | — |

## Kept on purpose

| Feature | Why |
| --- | --- |
| Wi-Fi and Bluetooth | Needed for controllers and file transfer |
| Samba server and SFTP | Send ROMs and files from a computer |
| ffmpeg, vlc, mpv | May be used by emulators or the interface; to be checked after the first build |
| Scraper | Downloads game artwork when Wi-Fi is on; to be reviewed after the first build |
| box64 | Used to run some PC software; to be reviewed in the licence audit |