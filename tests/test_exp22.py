"""Offline checks for the R5463 decoder, register and edition."""
import csv
import unittest

from experiments.exp22_sforza_r5463.run import (OUT, UNITS, decode, parse_signs,
                                                read_corrections, read_edition)


class R5463Tests(unittest.TestCase):
    def test_first_label_of_each_cell(self):
        rows = parse_signs("# note\nL01 G023 G099|G114 [G009|G023?] [G095↑~G216↓]\n")
        self.assertEqual(rows, {1: ["G023", "G099", "G009", "G095"]})

    def test_key_change_and_correction(self):
        key = {"G094": "a", "G046": "f"}
        fix = {(1, 2): dict(public="f", ours="z", basis="shape")}
        out = decode({1: ["G094", "G046", "G248"]}, key, fix)
        self.assertEqual([r["ours"] for r in out], ["(con)", "z", "?"])
        self.assertEqual([r["public_key"] for r in out], ["a", "f", "?"])

    def test_correction_must_match_what_it_replaces(self):
        fix = {(1, 1): dict(public="d", ours="u", basis="shape")}
        with self.assertRaises(ValueError):
            decode({1: ["G046"]}, {"G046": "f"}, fix)
        with self.assertRaises(ValueError):
            decode({1: []}, {}, fix)

    def test_saved_reading_and_edition_agree(self):
        with OUT.open(encoding="utf8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        self.assertEqual(len(rows), 1140)
        for line, words in read_edition().items():
            self.assertEqual(UNITS.findall(words),
                             [r["ours"] for r in rows if int(r["line"]) == line and r["ours"]])
        values = {r["ours"] for r in rows if r["ours"]}
        self.assertEqual(len(values), 23)
        self.assertNotIn("?", values)
        changed = {(int(r["line"]), int(r["token"])) for r in rows if r["basis"] not in ("key", "key change")}
        self.assertEqual(changed, set(read_corrections()))


if __name__ == "__main__":
    unittest.main()
