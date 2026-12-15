"""EXP19 manuscript, edition and statistical replay tests."""
import json
import re
import unicodedata
import unittest

from experiments.exp19_machiavelli_1510 import run, contexts


class TestEXP19(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run.report()
        docs = run.old.ROOT / "docs"
        cls.edition = (docs / "cyphersolver_submission_machiavelli_1510.md").read_text(encoding="utf-8")
        cls.notes = (docs / "NOTES.md").read_text(encoding="utf-8")
        cls.tables = []
        for body in cls.edition.split("| Lines | IT | EN | PL |\n")[1:]:
            cls.tables.append([line.split("|")[2:5] for line in body.split("\n\n")[0].splitlines()[1:]])

    def test_exact_replay(self):
        self.assertEqual(self.data, json.loads(run.OUT.read_text(encoding="utf-8")))
        self.assertEqual(self.data["inputs"], {
          "anchors.txt": "66a4a6ada994b9169c131343236332b857203a60d413bc0638b89f8fa41fa749",
          "changes.txt": "d0b41554614a1d946df128acdf75f6b068d10605403cbf9ef0fccbdc2dae6d69",
          "nomenclature.txt": "237d593a9f081d399b3eeeaaae9ae65996206ec1ca5f2108589a286fe428c0fe",
          "second.txt": "9a1f8915095e37b16c128002fc3bfc3e20d7cf1a31b124a85ac982017eeb3bdf"
        })
        self.assertEqual(self.data["base"], run.old.report()["freeze"])

    def test_witness_table(self):
        self.assertEqual(len(self.data["key"]), 86)
        for token, value in self.data["key"].items():
            refs = list(dict.fromkeys(self.data["evidence"][token]))
            self.assertTrue(refs and all(r.startswith(("130:", "136:")) for r in refs))
            self.assertIn(f"| `{token}` | {value} | {', '.join(refs)} |", self.edition)
        for k, v in run.old.report()["key"].items():
            self.assertEqual(self.data["key"][k], v)

    def test_reject_stale_edits_and_invented_literals(self):
        for edit in ["v|2|a|x", "v|1|aa|x", "v|1|a|"]:
            with self.assertRaises(ValueError):
                run.revise({"v": {"1": ["a"]}}, [edit])
        with self.assertRaises(KeyError):
            run.decode(["=arbitrary"], {})

    def test_groups_and_raw_rows(self):
        for doc, expected in zip(("v134", "v125"), [(414, 5, 2, 421), (628, 2, 77, 707)]):
            t = self.data["targets"][doc]
            self.assertEqual(tuple(t[k] for k in ("mapped", "literals", "uncertain", "signs")), expected)
            self.assertIsNone(t["words_read_fraction"])
            self.assertEqual(t["status"], "PARTIALLY_DECRYPTED")
            for row in t["rows"]:
                lab = row["line"]
                self.assertIn(f"{lab}  {row['signs']}\n{lab}  {row['raw']}\n", self.edition)
                marked = [x for x in row['signs'].split() if x.startswith("?")]
                self.assertEqual(re.findall(r"\[(\?[^]]+)\]", row["raw"]), marked)
            for s in t["unresolved"]:
                self.assertIn(f"- {s} (V/{doc[1:]} ", self.notes)

    def test_same_reference(self):
        groups = self.data["control"]["blocks"]
        self.assertEqual([(b["n"], b["errors"]) for b in groups], [(137, 9), (142, 9), (194, 28)])
        self.assertAlmostEqual(self.data["control"]["accuracy"], 1 - 46/473)
        for b, a in zip(groups, run.old.report()["control"]["blocks"], strict=True):
            self.assertEqual(b["reference"], a["reference"])
            for col in ["reference", "decoded", "signs"]:
                self.assertIn(b[col], self.edition)

    def test_translations(self):
        self.assertEqual(len(self.tables), 2)
        for table, totals in zip(self.tables, [(147, 7, 0), (203, 45, 24)]):
            for row in table:
                markers = [re.findall(r"\[\?|\[\.\.\.(?: \d+)?\]", col) for col in row]
                self.assertEqual(markers[0], markers[1])
                self.assertEqual(markers[0], markers[2])
            it = " ".join(row[0] for row in table)
            n = sum(any(c.isalnum() for c in w) for w in re.sub(r"\[.*?\]", "", it).split())
            self.assertEqual((n, it.count("[?"), it.count("[...]")), totals)

    def test_every_unmarked_v134_letter(self):
        spans = iter(["vechi", "franzese", "disegna", "la", "molt[?ink]", "quelli", "vol[?f1]rsi"])
        it = "".join(row[0] for row in self.tables[0])
        normalized = re.sub("[^a-z0-9?\\[\\]]", "", unicodedata.normalize("NFD", it.lower()))
        text = re.sub(r"\[\?[^]]+\]", lambda m: next(spans), normalized)
        raw = "".join(row["raw"] for row in self.data["targets"]["v134"]["rows"])
        self.assertEqual(text, raw.replace(".", ""))

    def test_context_boundaries(self):
        labels, spans = contexts.contexts("a ?1 ?2 b ?1".split(), {"a":"a", "b":"bbbbbb"})
        self.assertEqual(list(labels), ["?1", "?2", "?1"])
        self.assertEqual(spans, [("a", ""), ("", "bbbb"), ("bbbb", "")])

    def test_context_replay(self):
        saved = json.loads(contexts.OUT.read_text(encoding="utf-8"))
        self.assertEqual(contexts.evaluate(), saved["ranks"])
        self.assertEqual(contexts.evaluate(99999, True), saved["letters"])
        self.assertEqual(saved["letters"]["results"]["?c1"]["models"], ["l", "l"])
        self.assertGreater(saved["letters"]["results"]["?p"]["sensitivity"], .05)
        for label in saved["letters"]["results"]:
            self.assertNotIn(label, self.data["key"])
