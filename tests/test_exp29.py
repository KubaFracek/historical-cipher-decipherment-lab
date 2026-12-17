"""Offline checks for the letters in the count of Urbino's cipher."""
from difflib import SequenceMatcher
import unittest

from experiments.exp27_sforza_cotta import run as cotta
from experiments.exp29_sforza_urbino.run import (
    HERE, OUT, RECORDS, decode, departures, read_edition, table)


class UrbinoTests(unittest.TestCase):
    def test_edition_is_the_output_of_the_key(self):
        self.assertEqual(departures(read_edition()), [])

    def test_a_changed_word_is_reported(self):
        edition = read_edition()
        edition["5563.1.12"] = edition["5563.1.12"].replace("Pesaro", "Pisa")
        self.assertEqual([row[0] for row in departures(edition)], ["5563.1.12"])

    def test_every_row_has_an_edition(self):
        rows = {(r, s["row"]) for r in RECORDS for s in decode(r)}
        self.assertEqual(len(rows), len(read_edition()))

    def test_two_encipherments_agree(self):
        key = cotta.read_key("5559", HERE)
        a, b = (cotta.cipher_text(cotta.decode(r, key, HERE)) for r in ("5559", "5556"))
        self.assertGreater(SequenceMatcher(None, a, b, autojunk=False).ratio(), 0.9)

    def test_counts_and_saved_table(self):
        doubtful = {r: sum(s["kind"] == "doubtful" for s in decode(r)) for r in RECORDS}
        self.assertEqual(doubtful, {"5559": 1, "5556": 3, "5556b": 1, "5555": 0, "5563": 1})
        self.assertEqual(OUT.read_text(encoding="utf8"), table())


if __name__ == "__main__":
    unittest.main()
