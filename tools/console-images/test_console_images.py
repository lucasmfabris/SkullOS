# SPDX-License-Identifier: GPL-2.0-or-later
"""Tests with a small FAT32 image made here, so no build is needed."""

import gzip
import hashlib
import io
import struct
import tempfile
import unittest
from pathlib import Path

import console_images as ci

SECTOR, START, RESERVED, FAT_SECTORS, CLUSTERS = 512, 64, 32, 40, 4000
TREES = {"rg35xx-h": b"normal" * 300, "rg35xx-h-rev6-panel": b"rev6" * 300,
         "rg40xx-h": b"forty" * 300, "rg35xx-sp": b"flip" * 300}


def long_name(name, short):
    """Directory entries of a long file name, as FAT32 stores them."""
    total = 0
    for byte in short:
        total = ((total & 1) << 7 | total >> 1) + byte & 0xFF
    text = name + "\0" if len(name) % 13 else name
    raw = text.encode("utf-16le").ljust(-(-len(text) // 13) * 26, b"\xff")
    pieces = [raw[n:n + 26] for n in range(0, len(raw), 26)]
    out = b""
    for n in range(len(pieces), 0, -1):
        p = pieces[n - 1]
        order = n | (0x40 if n == len(pieces) else 0)
        out += struct.pack("<B10sBBB12sH4s", order, p[:10], 0x0F, 0, total, p[10:22], 0, p[22:])
    return out


def entry(short, attributes, cluster, size):
    return struct.pack("<11sB8xH4xHI", short, attributes, cluster >> 16, cluster & 0xFFFF, size)


def disk(trees=TREES, full_root=False):
    size = START + RESERVED + 2 * FAT_SECTORS + CLUSTERS
    image = bytearray(size * SECTOR)
    struct.pack_into("<I", image, 446 + 8, START)
    image[510:512] = b"\x55\xaa"
    boot = START * SECTOR
    struct.pack_into("<HBHB", image, boot + 11, SECTOR, 1, RESERVED, 2)
    struct.pack_into("<II", image, boot + 32, size - START, FAT_SECTORS)
    struct.pack_into("<IH", image, boot + 44, 2, 1)
    image[boot + 82:boot + 90] = b"FAT32   "
    image[boot + 510:boot + 512] = b"\x55\xaa"
    data = boot + (RESERVED + 2 * FAT_SECTORS) * SECTOR
    fat, following = {2: ci.Fat32.END}, 3

    def store(content):
        nonlocal following
        first, amount = following, -(-len(content) // SECTOR)
        following += amount
        for c in range(first, following):
            fat[c] = c + 1 if c + 1 < following else ci.Fat32.END
        place = data + (first - 2) * SECTOR
        image[place:place + len(content)] = content
        return first

    folder = b""
    for n, (tree, content) in enumerate(trees.items()):
        short = f"SUN50I~{n}DTB".encode()
        folder += long_name(f"{ci.DTB}{tree}.dtb", short)
        folder += entry(short, 0x20, store(content), len(content))
    root = entry(b"ROCKNIX    ", 0x08, 0, 0)
    root += long_name("device_trees", b"DEVICE~1   ") + entry(b"DEVICE~1   ", 0x10, store(folder), 0)
    if full_root:
        while len(root) < SECTOR:
            root += entry(f"FILE{len(root):04}TXT".encode(), 0x20, 0, 0)
    image[data:data + len(root)] = root
    for copy in range(2):
        for c, value in fat.items():
            struct.pack_into("<I", image, boot + (RESERVED + copy * FAT_SECTORS) * SECTOR + c * 4, value)
    return bytes(image)


class ChooseConsole(unittest.TestCase):
    def choose(self, image, tree="rg35xx-h"):
        file = io.BytesIO(image)
        journal = ci.Journal(file)
        ci.choose_console(journal, f"{ci.DTB}{tree}.dtb")
        return file, journal

    def test_copies_the_device_tree(self):
        file, journal = self.choose(disk())
        self.assertEqual(ci.Fat32(journal).read_file("dtb.img"), TREES["rg35xx-h"])

    def test_both_allocation_tables_are_equal(self):
        file, _ = self.choose(disk())
        first = (START + RESERVED) * SECTOR
        size = FAT_SECTORS * SECTOR
        content = file.getvalue()
        self.assertEqual(content[first:first + size], content[first + size:first + 2 * size])

    def test_full_root_folder_grows(self):
        _, journal = self.choose(disk(full_root=True))
        self.assertEqual(ci.Fat32(journal).read_file("dtb.img"), TREES["rg35xx-h"])

    def test_undo_restores_every_byte(self):
        image = disk(full_root=True)
        file, journal = self.choose(image)
        self.assertNotEqual(file.getvalue(), image)
        journal.undo()
        self.assertEqual(file.getvalue(), image)

    def test_missing_device_tree(self):
        with self.assertRaisesRegex(ci.Problem, "has no"):
            self.choose(disk(), "rg40xx-h-v2-panel")

    def test_refuses_to_replace(self):
        file, _ = self.choose(disk())
        with self.assertRaisesRegex(ci.Problem, "already has"):
            self.choose(file.getvalue())

    def test_not_an_image(self):
        with self.assertRaises(ci.Problem):
            self.choose(bytes(4096))


class Make(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)

    def built(self, name, content=None):
        (self.folder / name).write_bytes(gzip.compress(content or disk()))

    def make(self, *names, everything=False):
        made = ci.make(names, self.folder, self.folder, "1.0", everything, say=lambda _: None)
        return sorted(f.name for f in made)

    def test_usual_images(self):
        self.built("SkullOS-H700.aarch64-20270101-DDR4.img.gz")
        self.built("SkullOS-H700.aarch64-20270101-DDR3.img.gz")
        self.assertEqual(self.make(), ["SkullOS_RG35XXH_v.1.0_DDR4.img.gz",
                                       "SkullOS_RG35XXSP_v.1.0_DDR4.img.gz",
                                       "SkullOS_RG40XXH_v.1.0_DDR4.img.gz"])

    def test_every_version_has_its_own_device_tree(self):
        self.built("SkullOS-H700.aarch64-20270101-DDR4.img.gz")
        self.assertEqual(self.make("rg35xxh", everything=True),
                         ["SkullOS_RG35XXH_v.1.0_DDR4.img.gz",
                          "SkullOS_RG35XXH_v.1.0_DDR4_rev6.img.gz"])
        for ending, tree in (("", "rg35xx-h"), ("_rev6", "rg35xx-h-rev6-panel")):
            image = self.folder / f"SkullOS_RG35XXH_v.1.0_DDR4{ending}.img.gz"
            content = gzip.decompress(image.read_bytes())
            fat = ci.Fat32(ci.Journal(io.BytesIO(content)))
            self.assertEqual(fat.read_file("dtb.img"), TREES[tree])

    def test_r36s_only_changes_name(self):
        self.built("SkullOS-RK3326.aarch64-20270101-a.img.gz")
        self.assertEqual(self.make(), ["SkullOS_R36S_v.1.0_original.img.gz"])
        self.assertEqual((self.folder / "SkullOS_R36S_v.1.0_original.img.gz").read_bytes(),
                         (self.folder / "SkullOS-RK3326.aarch64-20270101-a.img.gz").read_bytes())

    def test_checksum(self):
        self.built("SkullOS-H700.aarch64-20270101-DDR4.img.gz")
        name, = self.make("rg40xxh")
        digest = hashlib.sha256((self.folder / name).read_bytes()).hexdigest()
        self.assertEqual((self.folder / f"{name}.sha256").read_text(), f"{digest}  {name}\n")

    def test_damaged_image_leaves_nothing_behind(self):
        name = "SkullOS-H700.aarch64-20270101-DDR4.img.gz"
        self.built(name)
        content = (self.folder / name).read_bytes()
        (self.folder / name).write_bytes(content[:len(content) // 2])
        with self.assertRaisesRegex(ci.Problem, "damaged"):
            self.make("rg35xxh")
        self.assertEqual([f.name for f in self.folder.iterdir()], [name])

    def test_nothing_built(self):
        with self.assertRaisesRegex(ci.Problem, "no built image"):
            self.make("rg35xxh")

    def test_image_for_r36s_clones(self):
        self.built("SkullOS-RK3326.aarch64-20270101-b.img.gz")
        self.assertEqual(self.make(), ["SkullOS_R36S_v.1.0_copia.img.gz"])


if __name__ == "__main__":
    unittest.main()
