"""Offline checks for the letters from Sarzana in sign family B."""
import unittest

from experiments.exp39_sforza_sarzana.run import (
    OUT, RECORDS, control, decode, departures, read_edition, table)

COUNTS = {  # record: (sign, doubtful, null, gap)
    "5562": (685, 2, 0, 0),
    "5572": (401, 0, 2, 0),
    "5573": (599, 0, 2, 1),
    "5575": (999, 0, 5, 2),
    "5576": (452, 0, 2, 0),
    "5577": (574, 0, 4, 0),
}


class SarzanaTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5562.14"] = edition["5562.14"].replace("Sarzane", "Savone")
        edition["5575.20"] = edition["5575.20"].replace("Serzene", "Savone")
        self.assertEqual([row[0] for row in departures(edition)], ["5562.14", "5575.20"])

    def test_counts_and_saved_table(self):
        self.assertEqual(sorted(COUNTS), sorted(RECORDS))
        for rec, want in COUNTS.items():
            kinds = [r["kind"] for r in decode(rec)]
            got = tuple(kinds.count(k) for k in ("sign", "doubtful", "null", "gap"))
            self.assertEqual(got, want, rec)
        self.assertEqual(OUT.read_text(encoding="utf8"), table())

    def test_letter_pairs_of_other_letters_prefer_the_key(self):
        ours, best = control()
        self.assertGreater(ours, best + 0.5)


if __name__ == "__main__":
    unittest.main()
