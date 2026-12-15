"""Render Plate 7: Original 1510 Manuscript Scan of Unread Dieci di Balia Dispatch to Niccolo Machiavelli (BNCF Carte Machiavelli V/134, 17 Aug 1510) paired side-by-side with Rosetta Key, Blind Statistical Verification, and Auditable Polish/English Translation."""

from __future__ import annotations

import json
import pathlib
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image

ROOT = pathlib.Path(r"d:\Dev\DeciphermentLab\HistoricalCiphers")
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
SCAN_PATH = ROOT / "scratch" / "machiavelli_1510" / "V134_136" / "02_BNCF0003856982_Carta_1_r.jpg"
EXP17_JSON = ROOT / "data" / "processed" / "exp17_machiavelli_1510_v134.json"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#222222",
    "axes.linewidth": 0.9,
})


def main() -> None:
    d17 = json.loads(EXP17_JSON.read_text(encoding="utf-8"))
    st = d17["v134_stats"]
    ho = d17["heldout_v136_validation"]

    fig = plt.figure(figsize=(19.2, 12.2), dpi=220, facecolor="#FAF9F6")

    # Banner
    fig.text(
        0.5, 0.972,
        "ORIGINAL 1510 MANUSCRIPT SCAN vs. DECIPHERMENT & TRANSLATION: UNREAD DISPATCH TO NICCOLÒ MACHIAVELLI",
        ha="center", va="top", fontsize=15.0, fontweight="bold", color="#111111",
    )
    fig.text(
        0.5, 0.942,
        "BNCF Firenze, Autografi Palatini, Carte Machiavelli V/134 (17 August 1510)  |  Dieci di Balìa → Niccolò Machiavelli  |  cyphersolver #2911 (Previously Unread)  |  Status: PARTIALLY_DECRYPTED",
        ha="center", va="top", fontsize=9.4, color="#3A3A3A",
    )

    # ── LEFT: Full Original 1510 Manuscript Scan with Clean Margin Anchor Callouts ──
    ax_im = fig.add_axes([0.025, 0.088, 0.445, 0.822], facecolor="#1E1E1E")
    im = Image.open(SCAN_PATH).convert("RGB")
    w_im, h_im = im.size
    # Trim thin black scanner border slightly while keeping full original leaf & official Decem Viri signature!
    im_crop = im.crop((int(w_im * 0.015), int(h_im * 0.015), int(w_im * 0.985), int(h_im * 0.82)))
    ax_im.imshow(im_crop)
    ax_im.set_xticks([])
    ax_im.set_yticks([])
    for sp in ax_im.spines.values():
        sp.set_edgecolor("#222222")
        sp.set_linewidth(1.2)
    ax_im.set_title("A. Original 1510 Cipher Letter to Niccolò Machiavelli (BNCF Carte Machiavelli V/134, c. 1r)", fontsize=10.2, fontweight="bold", pad=8, color="#111111")

    # Subtle numbered line-marker ticks on left margin of manuscript (matching cipher lines L2-L12)
    cw, ch = im_crop.size
    line_anchors = [
        (0.165, "L1"), (0.208, "L2"), (0.244, "L3"), (0.278, "L4"),
        (0.313, "L5"), (0.347, "L6"), (0.382, "L7"), (0.415, "L8"),
        (0.450, "L9"), (0.484, "L10"), (0.517, "L11"), (0.552, "L12"), (0.584, "L13"),
    ]
    for yf, lbl in line_anchors:
        ax_im.text(
            cw * 0.042, ch * yf, lbl,
            fontsize=7.3, fontweight="bold", color="#FFFFFF", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.16", facecolor="#164A8A", edgecolor="none", alpha=0.88),
        )

    fig.text(
        0.025, 0.072,
        "Archival Credit: Biblioteca Nazionale Centrale di Firenze (BNCF), Autografi Palatini, Carte Machiavelli V/134, f. 230 (17 Aug 1510; teca.bncf.firenze.sbn.it,\n"
        "BNCF0003856982). Su concessione del Ministero della Cultura / BNCF — non-commercial scholarly research reproduction; vietata l'ulteriore riproduzione a scopo di lucro.\n"
        "Rosetta Key Sources: BNCF Carte Machiavelli V/136 (cipher + transcription) & V/130 (Machiavelli's own interlinear decipherment, 29 Aug 1510).",
        fontsize=6.9, color="#444444", va="top",
    )

    # ── RIGHT-TOP: Statistical Verification & Rosetta Key Strip ────────────────
    ax_top = fig.add_axes([0.488, 0.675, 0.490, 0.240], facecolor="#FAF9F6")
    ax_top.axis("off")
    rect_t = patches.FancyBboxPatch((0.005, 0.015), 0.990, 0.970, boxstyle="round,pad=0.012", facecolor="#FFFFFF", edgecolor="#222222", linewidth=1.0, transform=ax_top.transAxes)
    ax_top.add_patch(rect_t)

    # Green verification header box
    vbox = patches.FancyBboxPatch((0.022, 0.56), 0.956, 0.38, boxstyle="round,pad=0.010", facecolor="#EBF7F2", edgecolor="#0E6B4E", linewidth=0.9, transform=ax_top.transAxes)
    ax_top.add_patch(vbox)
    ax_top.text(0.038, 0.85, "B. Blind Statistical & Held-Out Rosetta Proof (EXP17 — Zero Key Tuning on V/134)", fontsize=9.6, fontweight="bold", color="#0E5A40", transform=ax_top.transAxes)
    ax_top.text(
        0.038, 0.60,
        f"• Held-Out V/136 Rosetta Validation ({ho['total_chars']} unseen chars):  Accuracy = {ho['accuracy']*100:.2f}% (CER = {ho['cer']:.4f})\n"
        f"• Blind 6-Lang Showdown on V/134:  RENAISSANCE ITALIAN #1 (PPL5 = {st['language_ranking']['renaissance_italian']['perplexity_5gram']:.2f}, margin = +{st['margin_ll5_vs_runnerup']:.3f} over ES/LA/FR/PL/DE)\n"
        f"• Null Gates:  1,000-perm z = {st['z_perm_1000']:+.2f}σ (BH-FDR q = {st['bh_fdr_q']:.2e})  |  1,000-key-shuffle PPL5 = {st['key_shuffle_mean_ppl5']:.1f} vs {st['language_ranking']['renaissance_italian']['perplexity_5gram']:.2f} (z = {st['z_key_shuffle_1000']:+.2f}σ)",
        fontsize=7.3, color="#143D2D", transform=ax_top.transAxes, linespacing=1.42,
    )

    # Compact verified syllabic key excerpt
    ax_top.text(0.024, 0.455, "C. Verified 1510 Dieci di Balìa Syllabic-Homophonic Key Excerpt (67 Proven Entries from V/136 & V/130)", fontsize=8.8, fontweight="bold", color="#111111", transform=ax_top.transAxes)
    key_cols = [
        "r=a   BOX=e   q,d=i   o=o   π=u\nz=c   e=l   s=n   c=s   8=r   b=f",
        "aa=di   bb=ta   ss=ra   rr=so   tt=sa\na°=de   b°=te   f°=ge   i°=que  m°=lo",
        "c°=du   q°=ca   r°=va   2°=co   3°=no\nG=re    C=to    Θ=la    θ=ri    φ=ne",
        "≠=po   x=le   lx=ti/ci   y=ma   y~=mo\nx4=fa  w=da   $=li   4=pe   t:=che",
    ]
    for ci, txt in enumerate(key_cols):
        ax_top.text(0.024 + ci * 0.244, 0.34, txt, fontsize=6.85, family="DejaVu Sans Mono", color="#10375C", va="top", transform=ax_top.transAxes, linespacing=1.55)

    # ── RIGHT-BOTTOM: Auditable 2-Layer Edition & Polish/English Translation ──
    ax_ed = fig.add_axes([0.488, 0.032, 0.490, 0.628], facecolor="#FAF9F6")
    ax_ed.axis("off")
    rect_e = patches.FancyBboxPatch((0.005, 0.008), 0.990, 0.984, boxstyle="round,pad=0.010", facecolor="#FFFFFF", edgecolor="#222222", linewidth=1.0, transform=ax_ed.transAxes)
    ax_ed.add_patch(rect_e)

    ax_ed.text(0.022, 0.962, "D. Auditable 2-Layer Edition & Translation of Unread V/134 (17 August 1510)", fontsize=9.8, fontweight="bold", color="#111111", transform=ax_ed.transAxes)
    ax_ed.text(
        0.022, 0.930,
        "Clear Latin/Italian header & signature are verbatim from the leaf; Layer 1 = untouched Rosetta decode; [...] = unread/uncertain signs",
        fontsize=7.15, color="#555555", transform=ax_ed.transAxes,
    )

    blocks = [
        (
            "CLEAR HEADER (L1–L2): Opening & Delivery via Francesco Pandolfini",
            "ORIG:  Sp[ectabi]lis vir etc. Dopo la n[ost]ra de x. mandata ti p[er] mano del pandolphino comparse [L2a: date/letter] et di nuovo non haviamo di poi che dirti salvo —",
            "PL:    „Czcigodny Mężu itd. Po naszym liście z 10 [sierpnia], wysłanym Ci przez ręce Pandolfiniego, nadszedł [...] i nic nowego nie mamy Ci odtąd do powiedzenia, prócz tego...”",
            "EN:    \"Honorable Sir etc. After ours of the 10th sent to you by the hand of Pandolfini, [...] arrived, and of news we have nothing since to tell you except—\"",
        ),
        (
            "CIPHER BLOCK 1 (L2b–L4): Venetian Galleys, Civitavecchia, Genoa & the French Fleet",
            "L1 RAW: che intendiamo | pe galee ve[ni]tiane [...] salve [...] a Civita [...] in porto e da Genova [...] che la armata francese [...] assai [...] andarla a [...] la poi",
            "PL:    „...że dowiadujemy się [o] galerach weneckich [...] bezpiecznie [...] w Civita[vecchia] [...] w porcie i z Genui [...] że flota francuska [...] dość [...] wyruszyć przeciw niej [...]”",
            "EN:    \"...that we learn [of] Venetian galleys [...] safe [...] at Civita[vecchia] [...] in port and from Genoa [...] that the French fleet [...] quite [...] to go meet it [...]\"",
        ),
        (
            "CIPHER BLOCK 2 (L5–L6): Papal-Venetian Galleys at Torre di San Vincenzo (Tuscan Coast)",
            "L1 RAW: che decte galee ve[ni]tiane erano a la Torre a San Vincenti [...] a fare [...] di poi a Civita [...] che per hor[a] [...] per fare [...] facti",
            "PL:    „...że wspomniane galery weneckie stały pod Wieżą San Vincenzo [wybrzeże Toskanii] [...] aby dokonać [...] a następnie w Civita[vecchia] [...] że na razie [...] aby uczynić [...] czyny/działania [...]”",
            "EN:    \"...that the said Venetian galleys were at the Tower of San Vincenzo [Tuscan coast] [...] to carry out [...] afterwards at Civita[vecchia] [...] that for now [...] to perform [...] actions [...]\"",
        ),
        (
            "CIPHER BLOCK 3 (L7–L10): Affairs of Rome & the Duke of Urbino (Francesco Maria della Rovere)",
            "L1 RAW: delle cose di Roma [...] intendiamo che avanti hieri il Duca di Urbino [...] lasciato [...] [g]uardia in ques[t]... se ne torno in [...] cercano per timore [...]",
            "PL:    „...w sprawach Rzymu [...] dowiadujemy się, że przedwczoraj Książę Urbino [dowódca wojsk papieskich Juliusza II] [...] zostawiwszy [...] straż/załogę w [...] zawrócił do [...] ze strachu [...]”",
            "EN:    \"...concerning the affairs of Rome [...] we learn that the day before yesterday the Duke of Urbino [Papal commander] [...] having left [...] a garrison/guard in [...] returned to [...] out of fear [...]\"",
        ),
        (
            "CIPHER BLOCK 4 & CLEAR SIGNATURE (L11–L13): Troops on This Side & Official Florentine Seal",
            "L1+ORIG: in tal [...] di questa parte [...] le gente e per [...] a che parte [...] · B[e]n[e] vale Ex Palatio florentino Die xvij Augusti 1510. Decem Viri Libertatis et Balie R. P. Florentine",
            "PL:    „...w takim [...] z tej strony [...] wojska i dla [...] w którą stronę [...] · Bądź zdrów. Z Pałacu Florenckiego, dnia 17 sierpnia 1510. Dziesięciu Mężów Wolności i Balii Republiki Florenckiej.”",
            "EN:    \"...in such [...] from/on this side [...] the troops and for [...] to which side [...] · Farewell. From the Florentine Palace, 17 August 1510. The Ten of Liberty and Balìa of the Florentine Republic.\"",
        ),
    ]

    y = 0.896
    for hdr, raw, pl, en in blocks:
        ax_ed.text(0.022, y, hdr, fontsize=7.65, fontweight="bold", color="#164A8A", transform=ax_ed.transAxes)
        y -= 0.0195
        for txt, col, fam, wt in [
            (raw, "#444444", "DejaVu Sans Mono", "normal"),
            (pl,  "#0E5A40", "DejaVu Sans", "bold"),
            (en,  "#1F4E5F", "DejaVu Sans", "normal"),
        ]:
            lines = textwrap.wrap(txt, width=110 if fam == "DejaVu Sans" else 102)
            for ln in lines:
                ax_ed.text(0.025, y, ln, fontsize=6.25 if fam == "DejaVu Sans Mono" else 6.65, family=fam, fontweight=wt, color=col, transform=ax_ed.transAxes)
                y -= 0.0168
            y -= 0.0022
        y -= 0.0085

    out_path = ASSETS / "plate7_machiavelli_1510_v134_decipherment.png"
    fig.savefig(out_path, dpi=220, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()
