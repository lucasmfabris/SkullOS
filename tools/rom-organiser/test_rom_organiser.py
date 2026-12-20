"""Automated tests for the SkullOS ROM organiser"""

import tempfile
import unittest
import zipfile
from pathlib import Path

import rom_organiser as ro

class TestCleanName(unittest.TestCase):
    """Game names show in the menu."""

    def test_removes_region(self):
        self.assertEqual(ro.clean_name("Super Mario World (USA)"), "Super Mario World")

    def test_removes_several_tags(self):
        self.assertEqual(ro.clean_name("Zelda (Europe) [!]"), "Zelda")

    def test_keep_disc_number(self):
        self.assertEqual(
            ro.clean_name("Final Fantasy VII (USA) (Disc 1)"),
            "Final Fantasy VII (Disc 1)",
        )
    def test_keep_original_when_only_tags(self):
        self.assertEqual(ro.clean_name("(USA)"), "(USA)")


class TestDetectFolderName(unittest.TestCase):
    """System detection from a folder name."""

    def test_whole_name(self):
        self.assertEqual(ro.detect_folder_name("Super Nintendo"), "snes")

    def test_single_word(self):
        self.assertEqual(ro.detect_folder_name("My GBA"), "gba")

    def test_hyphens_and_underscores(self):
        self.assertEqual(ro.detect_folder_name("game-boy_color"), "gbc")
    def test_unknown_folder(self):
        self.assertIsNone(ro.detect_folder_name("_all"))

class TestDetectByExtension(unittest.TestCase):
    """System detection from a file extension."""

    def test_known_extension(self):
        self.assertEqual(ro.detect_by_extension(Path("Zelda.gba")), "gba")

    def test_uppercase_extension(self):
        self.assertEqual(ro.detect_by_extension(Path("Mario.SFC")), "snes")

    def test_shared_extension_is_not_guessed(self):
        self.assertIsNone(ro.detect_by_extension(Path("Crash.bin")))

class TestOrganise(unittest.TestCase):
    """Full runs of the organiser on a temporary ROM folder."""

    def setUp(self):
        #Runs before each test: a new empty folder.
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        # Runs after each test: delete the folder and everything in it.
        self.temp.cleanup()

    def make(self, relative_path, content=b""):
        """Create a file file inside the temporary ROM folder."""
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return path

    def systems(self):
        """Run the organiser and return {relative path: system id}."""
        result = ro.organise(self.root)
        return {
            path.relative_to(self.root).as_posix(): system
            for system, files in result.items()
            for path in files

        }

    def test_folder_name_is_used(self):
        self.make("Super Nintendo/Donkey Kong.zip")
        self.assertEqual(self.systems()["Super Nintendo/Donkey Kong.zip"], "snes")

    def test_ps1_disc_signature(self):
        self.make("_all/Spyro.bin", bytes(37664) + b"PLAYSTATION")
        self.assertEqual(self.systems()["_all/Spyro.bin"], "psx")

    def test_sega_cd_disc_signature(self):
        self.make("_all/Sonic CD.bin", bytes(16) + b"SEGADISCSYSTEM")
        self.assertEqual(self.systems()["_all/Sonic CD.bin"], "segacd")

    def test_empty_disc_is_unidentified(self):
        self.make("_all/Crash.bin")
        self.assertEqual(self.systems()["_all/Crash.bin"], "unidentified")

    def test_cue_sheet_hides_its_tracks(self):
        self.make("_all/Tekken (Track 1).bin", bytes (37664) + b"PLAYSTATION")
        self.make("_all/Tekken.cue", b'FILE "Tekken (Track 1).bin" BINARY\n')
        found = self.systems()
        self.assertEqual(found["_all/Tekken.cue"], "psx")
        self.assertNotIn("_all/Tekken (Track 1).bin", found)

    def test_zip_content(self):
        path = self.root / "_all" / "Kirby.zip"
        path.parent.mkdir(parents=True)
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("Kirby.gb", b"")
        self.assertEqual(self.systems()["_all/Kirby.zip"], "gb")

    def test_ignored_and_hidden_files_are_skipped(self):
        self.make("_all/cover.png")
        self.make(".skullos.overrides.json", b"{}")
        self.assertEqual(self.systems(), {})

    def test_manual_choice_wins(self):
        self.make("_all/Crash.bin")
        ro.save_overrides(self.root, {"_all/Crash.bin": "psx"})
        self.assertEqual(self.systems()["_all/Crash.bin"], "psx")

    def test_game_list_is_sorted_and_clean(self):
        self.make("_all/Zelda (Europe) [!].gba")
        self.make("_all/Kirby.gb")
        result = ro.organise(self.root)
        names = [game["name"] for game in ro.build_game_list(result, self.root)]
        self.assertEqual(names, ["Kirby", "Zelda"])




if __name__ == "__main__":
    unittest.main()
