"""Word count for the working R5512 edition. No images, no network."""
import csv
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "exp45_sforza_review" / "slots.tsv"
# Fully determined strings that still do not give a word.
NONSENSE = {("05", "19"), ("09", "19")}


def main():
    rows = list(csv.DictReader(SRC.open(encoding="utf-8-sig"), delimiter="\t"))
    read = codes = holes = 0
    hole_rows = []
    for row in rows:
        key = (row["line"], row["position"])
        flags = set(row["flags"].split(","))
        if key in NONSENSE or "unclear" in flags:
            holes += 1
            hole_rows.append((row["line"], row["position"], row["signs"], row["mechanical"], row["flags"]))
        elif flags == {"group"}:
            codes += 1
        else:
            read += 1
    total = len(rows)
    prose = total - codes
    print(f"slots {total}")
    print(f"read {read}")
    print(f"open_codes {codes}")
    print(f"holes {holes}")
    print(f"prose_share {read / prose:.3f}")
    print(f"all_share {read / total:.3f}")
    for item in hole_rows:
        print("\t".join(item))


if __name__ == "__main__":
    main()
