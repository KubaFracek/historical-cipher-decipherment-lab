from collections import Counter
import csv
from pathlib import Path
import re
from string import ascii_lowercase
if __package__:
    from .run import HERE, sample
else:
    from run import HERE, sample


def vocabulary():
    words = Counter()
    for path in sorted(HERE.parent.glob("exp*_sforza_*/edition.txt")):
        if int(path.parent.name[3:5]) > 42:
            continue
        for line in path.read_text(encoding="utf-8").lower().splitlines():
            line = re.sub(r"^\S+\s+", "", line)
            line = re.sub(r"\[[^]]*\]|\{[^}]*\}", " ", line)
            words.update(w.replace("v", "u") for w in re.findall("[a-z]+",line))
    return words


def vary():
    words = vocabulary()
    types = Counter(w for _,row in sample() for w in row.split()
                    if "p" in w and w!="per" and re.fullmatch("[a-z]+", w))
    rows = []
    for value in [*ascii_lowercase, "ss", ""]:
        matches = [w.replace("p", value) for w in types if w.replace("p", value) in words]
        rows.append((value or "NULL", len(matches), " ".join(matches)))
    return len(types), sorted(rows, key=lambda x: -x[1])


def slots():
    # Report mechanical uncertainty only. These categories are not editorial grades.
    for line, (label, text) in zip((HERE/"sample.txt").read_text().splitlines(),sample(),strict=True):
        number, *signs=line.split()
        assert label==number
        for j,(token,raw) in enumerate(zip(signs,text.split(),strict=True),1):
            flags = [desc for cond,desc in [
                (token.startswith("["),"group"),
                ("?" in token,"unclear"),
                ("K" in token,"double-c"),
                ("O" in token,"b-or-h")
            ] if cond]
            yield label,j,token,raw,",".join(flags) or "plain"


if __name__=="__main__":
    n, rows = vary()
    print("Distinct types excluding per, uncertain and compound readings", n)
    print(rows[:8])
    data=list(slots())
    print(len(data), Counter(row[-1] for row in data))
    for file,header,body in [("slots.tsv","line position signs mechanical flags",data),
                             ("alternatives.tsv","value hits matching_forms",rows)]:
        with (HERE/file).open("w",encoding="utf-8",newline="") as out:
            w=csv.writer(out,delimiter="\t",lineterminator="\n")
            w.writerow(header.split())
            w.writerows(body)
