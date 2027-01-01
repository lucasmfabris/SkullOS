# SkullOS console images

Makes one image per console, ready to flash with Rufus or balenaEtcher.
No file has to be copied to the card afterwards.

The H700 build makes one image for a whole family of consoles, and the
bootloader starts the console whose device tree is in the file `dtb.img`. This
tool puts that file inside the image. The R36S image already starts on its own
and only gets the new name.

`make docker-H700` and `make docker-RK3326` run it at the end, for the usual
version of each console.

## Which image to use

| Image | Console |
| --- | --- |
| `SkullOS_R36S_v.1.0_original.img.gz` | R36S, every original board |
| `SkullOS_R36S_v.1.0_copia.img.gz` | R36S clones, not tested |
| `SkullOS_RG40XXH_v.1.0_DDR4.img.gz` | Anbernic RG40XX H |
| `SkullOS_RG35XXH_v.1.0_DDR4.img.gz` | Anbernic RG35XX H |
| `SkullOS_RG35XXSP_v.1.0_DDR4.img.gz` | Anbernic RG35XX SP |

Some units have another memory type or another screen:

- Only the LED comes on: try the image that ends in `_DDR3`.
- The console starts, but the screen is garbled or black: try `_rev6` (RG35XX H) or `_v2` (RG40XX H, RG35XX SP).

## Usage

Run it in the repository folder, after a build. It needs only Python 3.

```
python3 tools/console-images/console_images.py                 # the usual image of every console
python3 tools/console-images/console_images.py rg35xxh --all   # every version for one console
python3 tools/console-images/console_images.py --version 1.1   # another version number
```

The images and their `.sha256` files go to `target/`.

## Flash

1. Do not unpack the `.img.gz`. Flashing erases the card.
2. **balenaEtcher:** Flash from file, choose the image and the card, Flash.
   **Rufus:** choose the card, SELECT the image, START.
3. Windows may ask to format the card afterwards. Choose Cancel: it cannot read
   the partition for the games.

## Tests

```
python3 -m unittest discover -s tools/console-images -v
```
