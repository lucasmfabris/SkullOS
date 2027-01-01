# Source code of the images

SkullOS contains software under the GNU GPL and other licences that require the
source code to be available to everyone who receives the program.

Each published image has a source archive in the same place, for as long as the
image is available: the files `SkullOS-<version>-sources.tar.*`. They contain:

- this repository at the commit of the image, with all patches and build scripts
- the original source archive of every package in the image, in `packages/`
- `PACKAGES.tsv`, with the version, licence and website of every package

## Unpack

    cat SkullOS-<version>-sources.tar.* | tar x

## Build

Put the content of `packages/` in the `sources/` folder of the repository and run
`make docker-RK3326` (R36S) or `make docker-H700` (RG40XX H, RG35XX H and SP). Packages written in Go or Rust also download their modules,
at the versions fixed in their own source code.

## Programs without source code

A few files are distributed by their makers only in compiled form: the Mali
graphics driver (Arm), the first boot stages (Rockchip) and the firmware of
wireless chips (linux-firmware). They are included unmodified, under the terms in
`/usr/share/licenses` of the image.

## Prepare the archive

After building an image from a commit, run:

    scripts/source_bundle RK3326

Use `H700` instead of `RK3326` for the H700 consoles.
