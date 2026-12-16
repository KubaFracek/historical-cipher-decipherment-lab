"""Verify EXP20 against the frozen rows and account for every editorial change."""
import json
import os
from pathlib import Path
import random
import re
import unittest

from experiments.exp20_machiavelli_1510 import run


class TestEXP20(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saved = json.loads(run.OUT.read_text(encoding="utf-8"))
        cls.docs = cls.saved["targets"]
        cls.edition = (run.ROOT / "docs/cyphersolver_submission_machiavelli_1510.md").read_text(encoding="utf-8")
        cls.tables = []
        for body in cls.edition.split("| Lines | IT | EN | PL |\n")[1:]:
            cls.tables.append([line.split("|")[2:5] for line in body.split("\n\n")[0].splitlines()[1:]])

    def test_distance_against_dynamic_program(self):
        randomizer = random.Random(42)
        for _ in range(100):
            a, b = ("".join(randomizer.choices("abc?", k=randomizer.randrange(80))) for _ in range(2))
            self.assertEqual(run.metric(a)(b), run.prior.old.distance(a, b))

    def test_select_printed_spans(self):
        data = ""
        for d, a, b in [(270, 3, 9), (276, 3, 8)]:
            for i in range(a, b+1):
                data += f'<span class="numero_paragrafo conta nosearch" id="np-1" data-pos="{d}/{i}">[{i}]</span>'
                if i == 3 and d == 270:
                    data += "exclude *À* skip"
                elif i == a or (d, i) == (270, 4):
                    data += "exclude *<b>È</b>* 14 *b"
                elif i == b:
                    data += "d* skip"
        self.assertEqual(run.printed(data), {"v134": "ae14bd", "v125": "e14bd"})

    def test_key_separation_and_replay(self):
        frozen = run.prior.report()
        for phase, docs, key in run.stages():
            for k, v in frozen["key"].items():
                self.assertEqual(key[k], v)
            for name, rows in docs.items():
                target = self.docs[name]
                seq = sum(rows.values(), [])
                raw = run.flatten(run.expand(seq, key))
                self.assertEqual(target[phase]["unknown"], raw.count("?"))
                self.assertEqual(target[phase]["length"], len(raw))
                self.assertEqual(target[phase]["groups"], len(seq))
                if phase == "review":
                    for (line, tokens), row in zip(rows.items(), target["rows"], strict=True):
                        self.assertEqual(row, dict(line=line, signs=" ".join(tokens), raw=run.expand(tokens, key)))
                        self.assertIn(f"{line}  {row['signs']}\n{line}  {row['raw']}\n", self.edition)

    def test_vote_table(self):
        doc = self.docs["v125"]
        votes = run.triangles("".join(row["raw"] for row in doc["rows"]))
        self.assertEqual(votes, doc["triangles"])
        decisions = "cc d d cc d d cc d cc d cc d d".split()
        self.assertEqual([i for i, (x, y) in enumerate(zip(votes, decisions, strict=True))
                          if x["votes"] != [y, y]], [3, 5])

    def test_uncertainty(self):
        for table, totals in zip(self.tables, [(155, 7), (284, 16)], strict=True):
            for row in table:
                self.assertEqual(len(row), 3)
                self.assertEqual(len(set(col.count("[?") for col in row)), 1)
            it = " ".join(row[0] for row in table)
            self.assertEqual((len(it.split()), it.count("[?")), totals)

    def test_complete_repair_ledger(self):
        for name, table in zip(["v134", "v125"], self.tables, strict=True):
            raw = "".join(row["raw"] for row in self.docs[name]["rows"]).replace(".", "")
            if name == "v134":
                changes = [("vechi", "vechia")]
            else:
                for choice in "cc d d cc d d cc d cc d cc d d".split():
                    raw = raw.replace("{d/cc}", choice, 1)
                changes = [("somaa", "somma"), ("dissitione", "dispositione"),
                           ("essore", "essere"), ("subitonon", "subitosi"),
                           ("fracesco", "francesco"), ("donote", "dovute"),
                           ("occoreva", "occorreva"), ("liquapao", "liqualise"),
                           ("vario", "varie"), ("qualipoi", "qualipuoi"),
                           ("[?ink]", ""), ("sipodubitare", "sipuodubitare")]
            for before, after in changes:
                self.assertEqual(raw.count(before), 1)
                raw = raw.replace(before, after)
            self.assertEqual(raw, run.norm("".join(r[0] for r in table)).replace("?", ""))

    def test_reference_comparison(self):
        for t, n, edits in zip(self.docs.values(), [686, 1223], [(27, 27, 20), (199, 124, 78)], strict=True):
            self.assertEqual(t["n"], n)
            self.assertEqual(t["null"]["at_least_as_good"], 0)
            for phase, count in zip(("exp19", "crosswalk", "review"), edits, strict=True):
                self.assertEqual(t[phase]["edits"], count)
                self.assertAlmostEqual(t[phase]["agreement"], 1 - count/n)
        if os.getenv("MACHIAVELLI_VOLUME"):
            source = Path(os.environ["MACHIAVELLI_VOLUME"]).read_text(encoding="utf-8")
            self.assertEqual(run.report(run.printed(source)), self.saved)
