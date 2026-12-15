"""Replay checks for the Florentine manuscripts and the editorial apparatus."""
import json
import re
import unittest

from experiments.exp18_machiavelli_1510 import run, variants
from src import SEED


class TestCollation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run.report()
        docs = run.ROOT / "docs"
        cls.edition = (docs / "cyphersolver_submission_machiavelli_1510.md").read_text(encoding="utf-8")
        cls.notes = (docs / "NOTES.md").read_text(encoding="utf-8")

    def test_freeze_and_replay(self):
        self.assertEqual(self.data["freeze"], "9c31a317b275b75eb9708d63ccad2cb4058060300e116dc1ad5a78dfb5c75c3a")
        self.assertEqual(self.data["seed"], SEED)
        self.assertEqual(self.data, json.loads(run.OUT.read_text(encoding="utf-8")))

    def test_all_entries_evidenced(self):
        key, evidence = run.compile_key(run.records("anchors.txt"))
        self.assertEqual(len(key), 72)
        self.assertEqual(key.keys(), evidence.keys())
        for sign, refs in evidence.items():
            self.assertTrue(refs)
            self.assertTrue(all(ref.startswith(("136:", "130:")) for ref in refs))
            self.assertIn(f"| `{sign}` | {key[sign]} | " + ", ".join(dict.fromkeys(refs)) + " |", self.edition)
        with self.assertRaises(TypeError):
            key["phi"] = "pi"

    def test_reject_conflicts_and_target_anchors(self):
        for invalid in ["130:3|a|x", "125:1|b|b", "134:1|b|b", "136:2|?b|b", "136:3|a b|a"]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                run.compile_key(["136:2|a|a", invalid])
        with self.assertRaises(KeyError):
            run.decode("unknown", {})

    def test_control_error_accounting(self):
        self.assertEqual(run.distance("kitten", "sitting"), 3)
        self.assertEqual(run.distance("abc", ""), 3)
        c = self.data["control"]
        self.assertEqual([(b["n"], b["errors"]) for b in c["blocks"]], [(137, 32), (142, 16), (194, 46)])
        self.assertEqual((c["errors"], c["n"]), (94, 473))
        self.assertAlmostEqual(c["cer"], 94/473)
        self.assertAlmostEqual(c["accuracy"], 1 - c["cer"])
        for b in c["blocks"]:
            self.assertIn(b["reference"], self.edition)
            self.assertIn(b["decoded"], self.edition)

    def test_target_coverage_and_boundaries(self):
        a, b = (self.data["targets"][name] for name in ("v134", "v125"))
        self.assertEqual([r["line"] for r in a["rows"]], ["2a", "2b"] + list(map(str, range(3, 14))))
        self.assertEqual([r["line"] for r in b["rows"]], list(map(str, range(1, 18))))
        self.assertEqual(a["rows"][0]["raw"], "giovannigirolami")
        self.assertEqual(a["rows"][-1]["raw"], "[?f1]rsi")
        self.assertEqual((a["signs"], a["uncertain"], b["signs"], b["uncertain"]), (420, 22, 709, 171))
        for t in (a, b):
            self.assertIsNone(t["words_read_fraction"])
            self.assertEqual(t["status"], "PARTIALLY_DECRYPTED")

    def test_unedited_rows_and_unknowns(self):
        for name, t in self.data["targets"].items():
            for r in t["rows"]:
                lab = r["line"]
                self.assertIn(f"{lab}  {r['signs']}\n{lab}  {r['raw']}\n", self.edition)
                marked = [s for s in r["signs"].split() if s.startswith("?")]
                self.assertEqual(re.findall(r"\[(\?[^]]+)\]", r["raw"]), marked)
            for s in t["unresolved"]:
                self.assertIn(f"- {s} (V/{name[1:]} ", self.notes)

    def test_parallel_gaps_and_counts(self):
        tables = self.edition.split("| Lines | IT | EN | PL |\n")[1:]
        self.assertEqual(len(tables), 2)
        for table, expected in zip(tables, [(8, 130, 17, 3, 2), (17, 93, 28, 45, 0)]):
            lines = table.split("\n\n")[0].splitlines()[1:]
            words = guesses = bare = double = 0
            for line in lines:
                _, _, it, en, pl, _ = line.split("|")
                markers = [re.findall(r"\[\?|\[\.\.\.(?: \d+)?\]", s) for s in (it, en, pl)]
                self.assertEqual(markers[0], markers[1])
                self.assertEqual(markers[0], markers[2])
                guesses += it.count("[?")
                bare += it.count("[...]")
                double += it.count("[... 2]")
                words += sum(any(c.isalpha() for c in w) for w in re.sub(r"\[.*?\]", "", it).split())
            self.assertEqual((len(lines), words, guesses, bare, double), expected)

    def test_exploratory_variants(self):
        output = variants.evaluate()
        self.assertEqual(output, json.loads(variants.OUT.read_text(encoding="utf-8")))
        for model in output.values():
            self.assertEqual(len(model), 11)
            for label, stats in model.items():
                self.assertNotIn(label, self.data["key"])
                self.assertGreater(min(stats["adjusted"], stats["vote_adjusted"]), 0.05)
