import unittest
from unittest.mock import patch
from zipfile import ZipFile

import build


class CitationTest(unittest.TestCase):
    videos = {"YnSIGlMCgKo": ("S8", 1500), "vbH9iXojmxw": ("P14", None)}
    url = "https://youtu.be/YnSIGlMCgKo?t=781"

    def test_note_or_topic_citation(self):
        self.assertEqual(build.check_link("13:01", self.url, self.videos, "S8"), ("S8", True))
        self.assertEqual(build.check_link("S8 13:01", self.url, self.videos), ("S8", True))
        self.assertEqual(build.seconds("1:01:22"), 3682)

    def test_mismatched_citations(self):
        for label in ("S8 13:10", "N8 13:01", "13:01", "S8 12:61"):
            with self.subTest(label=label), self.assertRaises(ValueError):
                build.check_link(label, self.url, self.videos)
        with self.assertRaises(ValueError):
            build.check_link("13:01", self.url, self.videos, "S7")
        with self.assertRaises(ValueError):
            build.check_link("S8 25:00", self.url.replace("781", "1500"), self.videos)

    def test_no_timestamp_for_essay_clip(self):
        url = "https://youtu.be/vbH9iXojmxw"
        self.assertEqual(build.check_link("P14", url, self.videos), ("P14", False))
        with self.assertRaises(ValueError):
            build.check_link("P14 0:00", url + "?t=0", self.videos)


class DistributionTest(unittest.TestCase):
    def test_index_links_every_note_and_resolves_nested_links(self):
        index = (build.REFS / "notes-index.md").read_text()
        targets = {build.REFS / url for _, url in build.LINK.findall(index) if not url.startswith("https:")}
        self.assertEqual(targets, set((build.REFS / "notes").glob("*.md")))

    def test_build_rejects_an_unlinked_source(self):
        read = build.pathlib.Path.read_text

        def missing_source(path, *args, **kwargs):
            text = read(path, *args, **kwargs)
            if path == build.REFS / "positioning.md":
                return text.replace("(notes/P-pitch-deck-clips.md)", "")
            return text

        videos, _ = build.note_index()
        with patch.object(build.pathlib.Path, "read_text", missing_source):
            with self.assertRaisesRegex(ValueError, "positioning.md lacks linked notes"):
                build.validate(videos)

    def test_standalone_works_without_the_skill_directory(self):
        guide = (build.ROOT / (build.NAME + ".md")).read_text()
        for name in build.KEEP:
            self.assertIn("## " + name, guide)
        for _, url in build.LINK.findall(guide):
            self.assertTrue(url.startswith("https://"), url)
            if url.startswith(build.NOTES_URL):
                self.assertTrue((build.REFS / url[len(build.NOTES_URL):]).is_file())
        self.assertNotIn("references/notes-index.md", guide)
        self.assertEqual(len({video for video, time in build.VIDEO.findall(guide) if time}), 98)
        self.assertEqual(len({video for video, _ in build.VIDEO.findall(guide)}), 103)

    def test_zips_match_the_source_including_metadata_and_icons(self):
        for kind, base in [("skill", build.SKILL.parent), ("plugin", build.ROOT)]:
            with ZipFile(build.ROOT / "dist" / f"{build.NAME}-{kind}.zip") as bundle:
                sources = {path.relative_to(base).as_posix() for path in build.SKILL.rglob("*") if path.is_file() and not path.name.startswith(".")}
                if kind == "plugin":
                    sources.update({"plugin.json", "README.md", "assets/logo.png", "LICENSE", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"})
                self.assertCountEqual(bundle.namelist(), sources)
                for name in sources:
                    self.assertEqual(bundle.read(name), (base / name).read_bytes(), name)
