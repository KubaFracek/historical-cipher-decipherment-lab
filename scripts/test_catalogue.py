"""Exercise the catalogue with temporary, fictional documents."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from catalogue import START, END, OLD, render


class CatalogueTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "docs" / "letters"
        self.folder.mkdir(parents=True)
        self.readme = self.root / "README.md"
        self.readme.write_text(
            f"Intro\n{START}\n{END}\n{OLD[0]}\n"
            "| [Example](docs/example.md) | 1501 | X | X | done | |\n"
            "| [Draft](docs/draft.md) | 1502 | X | X | assets/status/queue.svg | |\n"
            f"{OLD[1]}\nFooter\n", encoding="utf-8")
        (self.folder.parent / "example.md").touch()
        (self.root / "MANIFEST.sha256").write_text("0"*64+"  README.md\n")

    def index(self):
        return render(self.root)[self.readme].split(END)[0]

    def test_insert_edit_delete(self):
        initial = self.index()
        self.assertNotIn("Draft", initial)
        file = self.folder / "1480-Łódź (1).md"
        file.write_text("# A [letter] <x>\n", encoding="utf-8")
        text = self.index()
        self.assertLess(text.index("1480"), text.index("1501"))
        self.assertIn("%20%281%29.md", text)
        self.assertIn(r"A \[letter\] &lt;x&gt;", text)
        file.write_text("# New title\n<!-- year: 1820 -->",encoding="utf-8")
        self.assertLess(self.index().index("1501"), self.index().index("1820"))
        file.unlink()
        self.assertEqual(self.index(), initial)

    def test_unknown_date_and_stability(self):
        (self.folder / "README.md").touch()
        (self.folder / "sample.md").touch()
        output = render(self.root)
        self.assertIn("### Undated", output[self.readme])
        self.assertIn("2 catalogue entries", output[self.readme])
        for path, data in output.items():
            path.write_text(data, encoding="utf-8")
        self.assertEqual(output, render(self.root))

    def test_reject_broken_input(self):
        (self.folder / "bad.md").write_text("<!-- year: yesterday -->")
        with self.assertRaises(ValueError):
            render(self.root)
        self.readme.write_text(START+START+END)
        with self.assertRaises(ValueError):
            render(self.root)


if __name__ == "__main__":
    unittest.main()
