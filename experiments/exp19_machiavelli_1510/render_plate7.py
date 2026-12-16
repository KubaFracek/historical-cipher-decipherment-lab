"""Plot every transcribed group, in writing order, without embedding scans."""
import sys
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from experiments.exp19_machiavelli_1510.run import report
from experiments.exp18_machiavelli_1510.run import ROOT
from experiments.exp20_machiavelli_1510.run import OUT as COLLATION

INK, TEAL, RED, MUTED = "#122e3c", "#14665f", "#ba471c", "#475e68"
OUT = ROOT / "assets/plate7_machiavelli_1510_v134_decipherment.png"


def main():
    data = report()
    comparison = json.loads(COLLATION.read_text(encoding="utf-8"))["targets"]
    fig = plt.figure(figsize=(15, 9.6), facecolor="#fcfaf5")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 1500), ylim=(960, 0))
    ax.axis("off")

    def label(x, y, s, size=13, color=INK, face="Sans", bold=False, align="left"):
        ax.text(x, y, s, fontsize=size, color=color, family="DejaVu "+face,
                weight="bold" if bold else "normal", ha=align, va="center")

    def rule(y):
        ax.plot([54, 1446], [y, y], color="#acb8b6", lw=.9)

    label(54, 42, "PLATE  7     /     CARTE MACHIAVELLI     •     FLORENCE, AUGUST 1510", 12, TEAL, bold=True)
    label(1446, 42, "EXP20     /     BNCF", 12, TEAL, bold=True, align="right")
    label(52, 94, "Two dispatches in the printed record", 33, face="Serif")
    label(54, 146, "EXP19 groups before comparison with the edition", 14, MUTED)
    for x, col, s in [(806, TEAL, "Key applied"), (1011, MUTED, "Literal"), (1166, RED, "Unresolved group")]:
        ax.add_patch(Rectangle((x, 139), 14, 14, color=col))
        label(x+23, 146, s, 13, col, bold=True)
    rule(178)

    for x, doc, title, source_line, excerpt, en, pl in [
        (54, "v134", "V/134    ·    17 August", "11", "insulpo",
         "Along the Po", "Nad Padem"),
        (784, "v125", "V/125    ·    22 August", "4", "pierfracescotosinghi",
         "Pier [?Francesco] Tosinghi", "Pier [?Francesco] Tosinghi"),
    ]:
        target = data["targets"][doc]
        label(x, 219, title, 21, face="Serif")
        n, u = target["signs"], target["uncertain"]
        label(x, 259, f"{target['mapped']} by key + {target['literals']} literals / {n}", 14, TEAL, bold=True)
        label(x+660, 259, f"{u} unresolved  ({u/n:.1%})", 14, RED, bold=True, align="right")
        for idx, row in enumerate(target["rows"]):
            y = 294 + 17 * idx
            label(x+24, y, row["line"], 10, MUTED, "Sans Mono", align="right")
            for i, sign in enumerate(row["signs"].split()):
                color = RED if sign.startswith("?") else MUTED if sign.startswith("=") else TEAL
                ax.add_patch(Rectangle((x+38+11*i, y-5), 9, 10, fc=color))
        raw = next(r["raw"] for r in target["rows"] if r["line"] == source_line)
        assert excerpt in raw
        label(x, 617, f"LINE {source_line}    /    RAW", 11, MUTED, bold=True)
        label(x+182, 617, excerpt, 16, TEAL, "Sans Mono")
        for y, lang, phrase in [(655, "EN", en), (689, "PL", pl)]:
            label(x, y, lang, 11, MUTED, bold=True)
            label(x+57, y, phrase, 16, face="Serif")

    rule(728)
    label(54, 770, "Agreement with Fachard (2011)   /   1 − character error rate", 16, bold=True)
    for x, name, num in [(54, "v134", 270), (784, "v125", 276)]:
        doc = comparison[name]
        label(x, 814, f"Doc. {num}    {doc['exp19']['agreement']:.2%} frozen     →     {doc['review']['agreement']:.2%} after review", 15, TEAL, bold=True)
    label(54, 854, "Review used the printed text and the VI/82 key. Differences include spelling, abbreviation and ambiguous signs.", 13)
    rule(883)
    label(54, 919, "Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro", 11, MUTED)
    fig.savefig(OUT, dpi=135)
    plt.close(fig)


if __name__ == "__main__":
    main()
