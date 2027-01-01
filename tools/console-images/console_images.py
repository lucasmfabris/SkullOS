#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Makes one ready-to-flash image per console from the images of a build.

The H700 build makes one image for a whole family of consoles. Its bootloader
starts the console whose device tree is in the file dtb.img, and the build
leaves that file out. This tool puts it inside the image, so the card works
right after flashing it with Rufus or balenaEtcher.

It needs only Python 3, and no root access: the partition is edited inside the
image file, without mounting it.
"""

import argparse
import gzip
import hashlib
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

VERSION = "1.0"
BLOCK = 4 * 1024 ** 2
# The build calls the two R36S images "a" (original boards) and "b" (clones).
READABLE = {"a": "original", "b": "copia"}
DTB = "sun50i-h700-anbernic-"


@dataclass(frozen=True)
class Console:
    name: str       # as in the name of the image
    platform: str   # as in the names made by the build
    memories: tuple  # endings of the built images, the usual one first
    panels: tuple = (("", ""),)  # (ending, device tree), the usual one first


CONSOLES = {
    "r36s": Console("R36S", "RK3326", ("a", "b")),
    "rg40xxh": Console("RG40XXH", "H700", ("DDR4", "DDR3"),
                       (("", "rg40xx-h"), ("_v2", "rg40xx-h-v2-panel"))),
    "rg35xxh": Console("RG35XXH", "H700", ("DDR4", "DDR3"),
                       (("", "rg35xx-h"), ("_rev6", "rg35xx-h-rev6-panel"))),
    "rg35xxsp": Console("RG35XXSP", "H700", ("DDR4", "DDR3"),
                        (("", "rg35xx-sp"), ("_v2", "rg35xx-sp-v2-panel"))),
}


class Problem(Exception):
    """Something the user can act on."""


class Journal:
    """A file that can take back what was written to it.

    The unpacked image has gigabytes and each console changes a few kilobytes,
    so undoing the changes is much faster than unpacking it again.
    """

    def __init__(self, file):
        self.file, self.old = file, []

    def read(self, position, size):
        self.file.seek(position)
        return self.file.read(size)

    def write(self, position, data):
        self.old.append((position, self.read(position, len(data))))
        self.file.seek(position)
        self.file.write(data)

    def undo(self):
        while self.old:
            position, data = self.old.pop()
            self.file.seek(position)
            self.file.write(data)
        self.file.flush()


class Fat32:
    """The parts of FAT32 needed to copy a file to the root folder."""

    END = 0x0FFFFFFF

    def __init__(self, journal):
        self.j = journal
        mbr = journal.read(0, 512)
        start, = struct.unpack_from("<I", mbr, 446 + 8)
        if mbr[510:512] != b"\x55\xaa" or start == 0:
            raise Problem("the image has no partition table")
        self.offset = start * 512
        boot = self._read(0, 512)
        if boot[510:512] != b"\x55\xaa" or boot[82:87] != b"FAT32":
            raise Problem("the first partition of the image is not FAT32")
        sector, per_cluster, reserved, copies = struct.unpack_from("<HBHB", boot, 11)
        total, fat_sectors = struct.unpack_from("<II", boot, 32)
        self.root, info = struct.unpack_from("<IH", boot, 44)
        self.cluster = sector * per_cluster
        self.data = (reserved + copies * fat_sectors) * sector
        self.fats = [(reserved + n * fat_sectors) * sector for n in range(copies)]
        self.info = info * sector if info not in (0, 0xFFFF) else None
        count = (total - self.data // sector) // per_cluster + 2
        self.fat = list(struct.unpack(f"<{count}I", self._read(self.fats[0], count * 4)))

    def _read(self, position, size):
        return self.j.read(self.offset + position, size)

    def _write(self, position, data):
        self.j.write(self.offset + position, data)

    def _place(self, cluster):
        return self.data + (cluster - 2) * self.cluster

    def _chain(self, cluster):
        chain = []
        while 2 <= cluster < len(self.fat) and len(chain) < len(self.fat):
            chain.append(cluster)
            cluster = self.fat[cluster] & self.END
        return chain

    def _content(self, cluster):
        return b"".join(self._read(self._place(c), self.cluster) for c in self._chain(cluster))

    def _entries(self, cluster):
        """(name, first cluster, size) of everything in a folder"""
        data, long = self._content(cluster), ""
        for at in range(0, len(data), 32):
            e = data[at:at + 32]
            if e[0] == 0:
                return
            if e[0] == 0xE5:
                long = ""
            elif e[11] == 0x0F:  # a piece of a long name, last piece first
                piece = (e[1:11] + e[14:26] + e[28:32]).decode("utf-16le")
                long = piece.split("\0")[0] + long
            else:
                base, ext = (part.decode("latin-1").rstrip() for part in (e[:8], e[8:11]))
                name, long = long or (f"{base}.{ext}" if ext else base), ""
                if not e[11] & 0x08:  # not the label of the partition
                    high, = struct.unpack_from("<H", e, 20)
                    low, size = struct.unpack_from("<HI", e, 26)
                    yield name, high << 16 | low, size

    def read_file(self, path):
        """The content of a file, or None if it does not exist."""
        cluster, size = self.root, 0
        for part in path.split("/"):
            found = next((e for e in self._entries(cluster) if e[0].lower() == part.lower()), None)
            if found is None:
                return None
            _, cluster, size = found
        return self._content(cluster)[:size]

    def _allocate(self, amount):
        free = [c for c in range(2, len(self.fat)) if self.fat[c] & self.END == 0][:amount]
        if len(free) < amount:
            raise Problem("there is no space left in the boot partition of the image")
        for here, after in zip(free, free[1:] + [self.END]):
            self.fat[here] = after
        return free

    def add_to_root(self, base, ext, data):
        """Writes a new file with a short name in lower case."""
        clusters = self._allocate(-(-len(data) // self.cluster))
        for n, c in enumerate(clusters):
            piece = data[n * self.cluster:(n + 1) * self.cluster]
            self._write(self._place(c), piece.ljust(self.cluster, b"\0"))
        # 0x18: both parts of the name are in lower case. 0x5A21: 1 January 2025.
        entry = struct.pack("<8s3sBBBHHHHHHHI", base.upper().encode().ljust(8),
                            ext.upper().encode().ljust(3), 0x20, 0x18, 0, 0, 0x5A21, 0x5A21,
                            clusters[0] >> 16, 0, 0x5A21, clusters[0] & 0xFFFF, len(data))
        folder, content = self._chain(self.root), self._content(self.root)
        at = next((n for n in range(0, len(content), 32) if content[n] in (0, 0xE5)), None)
        if at is None:  # the folder is full, make it longer
            new, = self._allocate(1)
            self.fat[folder[-1]] = new
            folder.append(new)
            self._write(self._place(new), b"\0" * self.cluster)
            at = len(content)
        self._write(self._place(folder[at // self.cluster]) + at % self.cluster, entry)
        table = struct.pack(f"<{len(self.fat)}I", *self.fat)
        for fat in self.fats:
            self._write(fat, table)
        if self.info is not None:  # free space: unknown, the system counts it again
            self._write(self.info + 488, b"\xff" * 8)


def choose_console(journal, device_tree):
    fat = Fat32(journal)
    wanted = fat.read_file(f"device_trees/{device_tree}")
    if wanted is None:
        raise Problem(f"the image has no {device_tree}")
    if fat.read_file("dtb.img") is not None:
        raise Problem("the image already has a dtb.img, use the image made by the build")
    fat.add_to_root("dtb", "img", wanted)
    if Fat32(journal).read_file("dtb.img") != wanted:
        raise Problem("dtb.img was not written correctly")


def unpack(image, target):
    """gzip itself detects a damaged image. Empty parts take no disk space."""
    try:
        with gzip.open(image) as source, open(target, "wb") as out:
            while data := source.read(BLOCK):
                if data.count(0) == len(data):
                    out.seek(len(data), os.SEEK_CUR)
                else:
                    out.write(data)
            out.truncate()
    except (EOFError, gzip.BadGzipFile) as problem:
        raise Problem(f"{image.name} is damaged") from problem


def write_checksum(image):
    digest = hashlib.sha256()
    with open(image, "rb") as f:
        while data := f.read(BLOCK):
            digest.update(data)
    Path(f"{image}.sha256").write_text(f"{digest.hexdigest()}  {image.name}\n")


def pack(source, target):
    """The final name only appears when the image is complete."""
    unfinished = target.with_name(target.name + ".part")
    try:
        with open(unfinished, "wb") as out:
            if shutil.which("pigz"):  # the same as gzip, on all processor cores
                subprocess.run(["pigz", "-c", "-n", str(source)], stdout=out, check=True)
            else:
                with open(source, "rb") as f, \
                        gzip.GzipFile("", "wb", 6, out, mtime=0) as packed:
                    shutil.copyfileobj(f, packed, BLOCK)
        unfinished.replace(target)
    finally:
        unfinished.unlink(missing_ok=True)
    write_checksum(target)


def newest(folder, platform, memory):
    found = list(folder.glob(f"SkullOS-{platform}.*-{memory}.img.gz"))
    return max(found, key=lambda f: f.stat().st_mtime, default=None)


def make(names, folder, output, version, everything, say=print):
    """Returns the images made."""
    jobs = {}  # built image: what to make from it
    for name in names or CONSOLES:
        console, found = CONSOLES[name], False
        # The two R36S images are for different boards, so both are always made.
        both = everything or console.platform == "RK3326"
        for memory in console.memories if both else console.memories[:1]:
            image = newest(folder, console.platform, memory)
            if image is None:
                continue
            found = True
            for ending, tree in console.panels if everything else console.panels[:1]:
                kind = READABLE.get(memory, memory)
                target = output / f"SkullOS_{console.name}_v.{version}_{kind}{ending}.img.gz"
                jobs.setdefault(image, []).append((target, tree))
        if names and not found:
            raise Problem(f"no built image for {console.name} in {folder}")
    if not jobs:
        raise Problem(f"no built images in {folder}")

    output.mkdir(parents=True, exist_ok=True)
    made = []
    for image, targets in jobs.items():
        say(f"From {image.name}:")
        with tempfile.TemporaryDirectory(prefix=".console-images-", dir=output) as temporary:
            disk = Path(temporary) / "disk.img"
            for target, tree in targets:
                say(f"  {target.name}")
                if not tree:  # ready as it is, only the name changes
                    unfinished = Path(temporary) / target.name
                    shutil.copyfile(image, unfinished)
                    unfinished.replace(target)
                    write_checksum(target)
                else:
                    if not disk.exists():
                        unpack(image, disk)
                    with open(disk, "r+b") as f:
                        journal = Journal(f)
                        choose_console(journal, f"{DTB}{tree}.dtb")
                        f.flush()
                        pack(disk, target)
                        journal.undo()
                made.append(target)
    return made


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("console", nargs="*", metavar="console",
                        help=f"{', '.join(CONSOLES)} (default: every console with a built image)")
    parser.add_argument("--folder", type=Path, default=Path("target"),
                        help="where the build left its images (default: target)")
    parser.add_argument("--output", type=Path, help="where to write (default: the same folder)")
    parser.add_argument("--version", default=VERSION, help=f"default: {VERSION}")
    parser.add_argument("--all", action="store_true",
                        help="also the other memory type and the other screen")
    options = parser.parse_args()
    unknown = [c for c in options.console if c not in CONSOLES]
    if unknown:
        parser.error(f"unknown console: {', '.join(unknown)}")
    try:
        made = make(options.console, options.folder, options.output or options.folder,
                    options.version, options.all)
    except (Problem, OSError, subprocess.CalledProcessError) as problem:
        sys.exit(f"ERROR: {problem}")
    print(f"Done: {len(made)} image(s) in {(options.output or options.folder).resolve()}")


if __name__ == "__main__":
    main()
