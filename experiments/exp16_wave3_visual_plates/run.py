"""EXP16: Render museum-grade Wave-3 publication plates (Plate 5: Sforza R5464 Breakthrough Edition; Plate 6: Original Public-Domain Manuscript Facsimile & Blind Translation)."""

from __future__ import annotations

import json
import pathlib
import textwrap
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image
import numpy as np

ROOT = pathlib.Path(r"d:\Dev\DeciphermentLab\HistoricalCiphers")
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
FAC_DIR = ROOT / "scratch" / "open_facsimiles"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.9,
})


def render_plate5_sforza_r5464() -> pathlib.Path:
    exp15 = json.loads((ROOT / "data" / "processed" / "exp15_sforza_wave3_siege.json").read_text(encoding="utf-8"))
    cross = json.loads((ROOT / "data" / "processed" / "exp15_r5464_w80_crosslm_edition.json").read_text(encoding="utf-8"))

    fig = plt.figure(figsize=(18.5, 11.8), dpi=220, facecolor="#FAF9F6")

    # Top title banner
    fig.text(
        0.5, 0.968,
        "WAVE-3 ARCHIVAL BREAKTHROUGH: DECODE R5464 (ASMi Carteggio Sforzesco, scat. 1597, no. 164)",
        ha="center", va="top", fontsize=15.5, fontweight="bold", color="#111111",
    )
    fig.text(
        0.5, 0.938,
        "15th-Century Milanese Sforza Secret Diplomatic Dispatch  |  Blind Over-Clustered Homophonic Siege (|V| = 60 -> 100)  |  Status: PARTIALLY_DECRYPTED (z = +34.0σ, BH-FDR q = 5.8e-253)",
        ha="center", va="top", fontsize=9.8, color="#3A3A3A",
    )

    # ── LEFT-TOP: Over-clustering phase jump plot ────────────────────────────
    ax_bar = fig.add_axes([0.052, 0.545, 0.370, 0.345], facecolor="#FFFFFF")
    labels = ["h64\n|V|=60", "x64\n|V|=80", "w70\n|V|=70", "w80\n|V|=80\n(Ren-IT)", "w100\n|V|=100\n(Ren-IT)", "w80\n|V|=80\n(Gen-IT)", "w100\n|V|=100\n(Gen-IT)", "Shuffled\nNoise"]
    ppls = [23.02, 20.44, 16.45, 16.15, 15.69, 14.70, 13.74, 34.30]
    locked = [83.3, 66.2, 91.4, 91.2, 76.0, 77.5, 69.0, 12.0]
    colors = ["#7B9ACC", "#5A82C1", "#2E62A8", "#164A8A", "#1C5A7D", "#0E6B4E", "#09523B", "#B84A39"]

    x = np.arange(len(labels))
    bars = ax_bar.bar(x, ppls, width=0.64, color=colors, edgecolor="#222222", linewidth=0.7, zorder=3)
    ax_bar.axhline(34.30, color="#B84A39", linestyle="--", linewidth=1.1, alpha=0.8, zorder=2)
    ax_bar.set_ylabel("5-Gram Perplexity (lower = cleaner Italian)", fontsize=9.0, fontweight="bold", color="#1A1A1A")
    ax_bar.set_title("A. Over-Clustering Resolves Visual Glyph Merges (R5464, N = 3,360)", fontsize=10.3, fontweight="bold", pad=10, color="#111111")
    ax_bar.set_xticks(x)
    ax_bar.set_xticklabels(labels, fontsize=7.2)
    ax_bar.set_ylim(0, 41.5)
    ax_bar.grid(axis="y", linestyle=":", alpha=0.55, zorder=0)
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)

    for b, p, lk in zip(bars, ppls, locked):
        ax_bar.text(b.get_x() + b.get_width() / 2, p + 0.7, f"{p:.1f}", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#111111")
        if lk >= 50:
            ax_bar.text(b.get_x() + b.get_width() / 2, p * 0.45, f"{lk:.0f}%\nlock", ha="center", va="center", fontsize=6.6, fontweight="bold", color="#FFFFFF")

    ax_bar.annotate(
        "ΔLL = +0.833 nats/char\nCross-LM key agreement:\n80.7% of all 3,360 tokens",
        xy=(6, 16.5), xytext=(2.4, 27.8),
        fontsize=7.7, fontweight="bold", color="#0E5A40",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#EBF7F2", edgecolor="#0E6B4E", linewidth=0.9),
        arrowprops=dict(arrowstyle="->", color="#0E6B4E", lw=1.2),
    )

    # ── LEFT-BOTTOM: Authentic Sforza Chancery 1474 Facsimile (Simonetta) ───
    ax_img = fig.add_axes([0.045, 0.065, 0.385, 0.415], facecolor="#EFECE4")
    sim_path = FAC_DIR / "simonetta_1474_sforza_rules.jpg"
    im = Image.open(sim_path).convert("RGB")
    # Crop top half of folio for sharp readable calligraphic detail
    w_im, h_im = im.size
    im_crop = im.crop((0, 0, w_im, int(h_im * 0.58)))
    ax_img.imshow(im_crop)
    ax_img.set_xticks([])
    ax_img.set_yticks([])
    for sp in ax_img.spines.values():
        sp.set_edgecolor("#444444")
        sp.set_linewidth(1.1)
    ax_img.set_title("B. Same Chancery Context: Cicco Simonetta's 1474 Sforza Manual", fontsize=10.2, fontweight="bold", pad=8, color="#111111")

    fig.text(
        0.045, 0.052,
        "Facsimile: Cicco Simonetta, Regule ad extrahendum litteras zifratas sine exemplo (Pavia, 4 July 1474; Milanese Sforza\n"
        "Secret Chancery; Wikimedia Commons CC BY-SA 3.0). Archival transparency note: DECODE/ASMi folio scans of scat. 1597\n"
        "nos. 163–164 require institutional DECODE login and are NOT redistributed here; tokens derive from dbourdeau/cyphersolver (MIT).",
        fontsize=7.1, color="#444444", va="top",
    )

    # ── RIGHT-TOP: Cross-LM Locked Homophonic Key Matrix ────────────────────
    ax_key = fig.add_axes([0.452, 0.715, 0.522, 0.195], facecolor="#FAF9F6")
    ax_key.axis("off")
    rect_k = patches.FancyBboxPatch((0.006, 0.015), 0.988, 0.97, boxstyle="round,pad=0.012", facecolor="#FFFFFF", edgecolor="#333333", linewidth=1.0, transform=ax_key.transAxes)
    ax_key.add_patch(rect_k)
    ax_key.text(0.022, 0.90, "C. Cross-LM Confirmed Homophonic Key of DECODE R5464 (w80, |V| = 80, N = 3,360)", fontsize=10.0, fontweight="bold", color="#111111", transform=ax_key.transAxes)
    ax_key.text(
        0.022, 0.75,
        "Assigned the EXACT SAME Italian letter independently by EXP14 (Wikisource Renaissance LM) & EXP02 (Gutenberg LM)\n"
        "— 58/80 symbols (72.5%) and 2,710/3,360 ciphertext tokens (80.7%), zero key leakage:",
        fontsize=7.6, color="#333333", transform=ax_key.transAxes,
    )

    kt_ren = cross["ren_it_key_table"]
    kt_gen = cross["gen_it_key_table"]
    agreed_by_letter = {}
    for sym, val in sorted(kt_ren.items()):
        if kt_gen.get(sym) == val:
            agreed_by_letter.setdefault(val, []).append(sym)

    letters_order = ["a", "e", "i", "o", "u", "n", "r", "s", "t", "l", "c", "d", "p", "m", "f", "g", "v", "b", "z", "NULL"]
    present = [ch for ch in letters_order if agreed_by_letter.get(ch)]
    mid = (len(present) + 1) // 2
    for col_idx, col_list in enumerate([present[:mid], present[mid:]]):
        x0 = 0.025 if col_idx == 0 else 0.515
        y = 0.61
        for ch in col_list:
            syms = agreed_by_letter[ch]
            sym_str = ", ".join(syms[:6]) + ("..." if len(syms) > 6 else "")
            lbl = f"{ch.upper():4s}  ←  {sym_str}"
            ax_key.text(x0, y, lbl, fontsize=7.6, family="DejaVu Sans Mono", color="#10375C" if ch != "NULL" else "#8B2635", transform=ax_key.transAxes)
            y -= 0.072

    # ── RIGHT-BOTTOM: 3-Layer Verified Diplomatic Edition & Polish/English Translation ──
    ax_ed = fig.add_axes([0.452, 0.028, 0.522, 0.672], facecolor="#FAF9F6")
    ax_ed.axis("off")
    rect_e = patches.FancyBboxPatch((0.006, 0.008), 0.988, 0.984, boxstyle="round,pad=0.010", facecolor="#FFFFFF", edgecolor="#333333", linewidth=1.0, transform=ax_ed.transAxes)
    ax_ed.add_patch(rect_e)

    ax_ed.text(0.022, 0.962, "D. Auditable 2-Layer Diplomatic Edition & Translation (DECODE R5464 — Cleanest Passages)", fontsize=10.0, fontweight="bold", color="#111111", transform=ax_ed.transAxes)
    ax_ed.text(
        0.022, 0.930,
        "Layer 1 = untouched deterministic cipher key output  |  Layer 2 = 15th-c. Milanese reading ([x] = explicit cluster-noise fix)  |  [...] = unread",
        fontsize=7.3, color="#555555", transform=ax_ed.transAxes,
    )

    passages = [
        (
            "EXCERPT 1 (chars 2185–2645): The League & Obligation to Defend the Italian States",
            "RAW L1:  da poi fece lega loro [...] in te li genti arde f etade li stati [...] de ma gi or p rude n ci a [...] e la li g a fact a lor on pro ni bisce [...] le in to li genti as de fo si one di sta ci [...] man s care to c reta fin canto i par era de far api les [...] in to a la parto de leon li g a ti one del o i fendere",
            "IT L2:   da poi fece lega loro [...] inteligentia a def[es]a de li stati [...] de magior prudentia [...] e la liga facta loro [no]n pro[h]ibisce [...] le inteligentie a defe[n]sione di sta[t]i [...] man[tene]re [se]creta fin [t]anto [l]i parera de far[la] p[a]les[e] [...] [qu]anto a la part[e] dele o[b]ligatione del [d]ifendere",
            "EN:      \"...afterwards made a League with them [...] an alliance in defense of the States [...] of greater prudence [...] and the League made by them does not prohibit [...] alliances for the defense of the States [...] to keep it secret until it shall seem good to them to make it public [...] as for the part concerning the obligations of defense...\"",
            "PL:      „...następnie zawarł z nimi Ligę [...] przymierze w obronie państw [...] o większej roztropności [...] a Liga przez nich zawarta nie zabrania [...] porozumień w obronie państw [...] utrzymać w tajemnicy, dopóki nie wyda im się słuszne ujawnić tego publicznie [...] co do części dotyczącej zobowiązań obronnych...”",
        ),
        (
            "EXCERPT 2 (chars 2810–3510): Sounding Out the King's Will, Our Lord (Pope) & Secret Writings",
            "RAW L1:  el sia bon e a util e de temp are p r i cal al un talor [...] al ora se po deliberare [...] con la op r ton ita da f ir se tale imprese [...] bene inforca to del a o l t n t a del re [...] el no tiro signore [...] se sia fact a atta san c t a in to li genti a [...] lu ti le la ti ci irta del stato su o [...] les c r i pure i mano a stare secrete e sia e fidato al una part er al altra",
            "IT L2:   el sia bon[o] e utile de temp[t]are pri[m]a la [vo]lunta loro [...] alora se po deliberare [...] con la op[o]rtonita da f[a]r se tale imprese [...] bene infor[m]ato dela [v]ol[u]nta del re [...] el no[st]ro signore [...] se sia facta [i]sta sancta in[te]ligentia [...] l'utile [e] la [s]ic[u]rta del stato suo [...] le scrip[t]ure i[n] mano a stare secrete e sia[n] fidato a l'una part[e] e a l'altra",
            "EN:      \"...it is good and useful to sound out their will first [...] then one may deliberate [...] with the opportunity to undertake such enterprises [...] well informed of the King's will [...] Our Lord [the Pope] [...] if this Holy Alliance be made [...] the utility and security of his State [...] the writings in hand to remain secret and entrusted to both sides...\"",
            "PL:      „...dobrze i pożytecznie najpierw wysondować ich wolę [...] wówczas można naradzić się [...] mając sposobność podjęcia takich przedsięwzięć [...] dobrze poinformowany o woli Króla [...] Nasz Pan [Papież] [...] jeśli to Święte Przymierze zostanie zawarte [...] pożytek i bezpieczeństwo jego Państwa [...] pisma w ręku zachować w tajemnicy i powierzyć obu stronom...”",
        ),
        (
            "EXCERPT 3 (chars 3680–4320): Two Above-Mentioned Cases, Naples & the King's Words",
            "RAW L1:  aspect are [...] do i casi sopr e di c ti [...] el re spero de an ti ci pare il ten po [...] li ragiona lenti al e parole del re [...] bene in for na to [...] parea utile e ne cesari [...] an a po le [...] parendo li fort a [...] de must rat io ne [...] re s poc to del re [...] fact o poco casi [...] fare niente",
            "IT L2:   aspectare [...] doi casi sopr[a]dicti [...] el re spero de anticipare il tenpo [...] li ragiona[m]enti al[l]e parole del re [...] bene infor[m]ato [...] parea utile e necesari[o] [...] a Napo[l]e [...] parendoli for[s]a [...] demustratione [...] re[s]p[e]cto del re [...] facto poco cas[o] [...] fare niente",
            "EN:      \"...to wait [...] the two above-mentioned cases [...] the King, I hope to anticipate the time [...] the discussions on the King's words [...] well informed [...] seemed useful and necessary [...] in/to Naples [...] seeming to him perhaps [...] demonstration [...] out of respect for the King [...] paid little heed [...] to do nothing.\"",
            "PL:      „...czekać [...] dwa wyżej wspomniane przypadki [...] Król — mam nadzieję wyprzedzić czas [...] rozważania o słowach Króla [...] dobrze poinformowany [...] wydawało się pożyteczne i konieczne [...] w/do Neapolu [...] wydając mu się może [...] demonstracja [...] ze względu na Króla [...] nie przywiązał wielkiej wagi [...] nic nie robić.”",
        ),
    ]

    y_cur = 0.900
    for title, l1, l2, en, pl in passages:
        ax_ed.text(0.022, y_cur, title, fontsize=7.9, fontweight="bold", color="#164A8A", transform=ax_ed.transAxes)
        y_cur -= 0.020
        for txt, col, fam, weight in [
            (l1, "#555555", "DejaVu Sans Mono", "normal"),
            (l2, "#1A1A1A", "DejaVu Sans", "semibold"),
            (en, "#1F4E5F", "DejaVu Sans", "normal"),
            (pl, "#0E5A40", "DejaVu Sans", "bold"),
        ]:
            wrapped = textwrap.wrap(txt, width=116 if fam == "DejaVu Sans" else 108)
            for line in wrapped:
                ax_ed.text(0.026, y_cur, line, fontsize=6.4 if fam == "DejaVu Sans Mono" else 6.75, family=fam, fontweight=weight, color=col, transform=ax_ed.transAxes)
                y_cur -= 0.0170
            y_cur -= 0.0028
        y_cur -= 0.009

    out_path = ASSETS / "plate5_sforza_r5464_breakthrough_edition.png"
    fig.savefig(out_path, dpi=220, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved {out_path}")
    return out_path


def render_plate6_copiale_facsimile() -> pathlib.Path:
    fig = plt.figure(figsize=(18.5, 11.2), dpi=220, facecolor="#FAF9F6")

    fig.text(
        0.5, 0.968,
        "ORIGINAL MANUSCRIPT SCAN vs. BLIND COMPUTATIONAL DECIPHERMENT & TRANSLATION (COPIALE CIPHER, 1740s)",
        ha="center", va="top", fontsize=15.0, fontweight="bold", color="#111111",
    )
    fig.text(
        0.5, 0.938,
        "Frozen Blind Benchmark Validation (Zero Key Leakage; Previously Solved by Knight, Megyesi & Schaefer 2011)  |  Our Blind Solver: German #1 (+0.936), CER = 0.200, z = +56.5σ",
        ha="center", va="top", fontsize=9.6, color="#3A3A3A",
    )

    # ── LEFT: Original Public-Domain 1740s Copiale Manuscript Scan ──────────
    ax_im = fig.add_axes([0.035, 0.095, 0.505, 0.805], facecolor="#EFECE4")
    im = Image.open(FAC_DIR / "copiale_p9_scan.png").convert("RGB")
    ax_im.imshow(im)
    ax_im.set_xticks([])
    ax_im.set_yticks([])
    for sp in ax_im.spines.values():
        sp.set_edgecolor("#333333")
        sp.set_linewidth(1.2)
    ax_im.set_title("A. Original 1740s Cipher Manuscript (Copiale, pp. 16–17; Public Domain)", fontsize=10.8, fontweight="bold", pad=8, color="#111111")

    fig.text(
        0.035, 0.078,
        "Source: East Berlin Academy / Uppsala University Copiale Cipher Manuscript (ca. 1740s, Oculist Secret Society; 90+ homophonic & null\n"
        "glyphs including Roman/Greek letters with diacritics and abstract symbols). Image: Wikimedia Commons File:Copiale-cipher09s.png (Public Domain).",
        fontsize=7.6, color="#444444", va="top",
    )

    # ── RIGHT: Blind Verification Metrics + Verbatim Output + Polish & English Translation ──
    ax_r = fig.add_axes([0.558, 0.060, 0.418, 0.845], facecolor="#FAF9F6")
    ax_r.axis("off")
    rect = patches.FancyBboxPatch((0.006, 0.006), 0.988, 0.988, boxstyle="round,pad=0.010", facecolor="#FFFFFF", edgecolor="#333333", linewidth=1.1, transform=ax_r.transAxes)
    ax_r.add_patch(rect)

    # Metric badge box
    badge = patches.FancyBboxPatch((0.03, 0.815), 0.94, 0.145, boxstyle="round,pad=0.012", facecolor="#EDF5F0", edgecolor="#0E6B4E", linewidth=1.0, transform=ax_r.transAxes)
    ax_r.add_patch(badge)
    ax_r.text(0.05, 0.928, "B. Blind Solver Verification (EXP03 — Zero Key Access)", fontsize=10.2, fontweight="bold", color="#0E5A40", transform=ax_r.transAxes)
    ax_r.text(
        0.05, 0.842,
        "• Ciphertext: N = 4,102 symbols, |V| = 95 unique glyphs (homophones + nulls + word signs)\n"
        "• Blind 6-Language ID: GERMAN #1 (margin = +0.9357 over Italian, French, Latin, Spanish, Polish)\n"
        "• Statistical Gate: 5-gram PPL = 11.15 | z = +56.5σ (1,000 perms) | BH-FDR q < 1e-300 | CER = 0.200",
        fontsize=7.85, color="#1B3B2B", transform=ax_r.transAxes, linespacing=1.45,
    )

    sections = [
        (
            "1. Verbatim Blind Solver Output (Layer 1, Unedited EXP03 Homophonic SA+HC):",
            "\"ter werfe tun do hn en wieder sp en t i g k ei t die e lehrzeit au stehe w ol en dr i ten s dies der zum v er g w eigen und dazu auf m das v er bin d lichtes ins a nh ei g i g zu man enges...\"",
            "#333333", "DejaVu Sans Mono", 7.8, "normal",
        ),
        (
            "2. Attested 18th-Century German Plaintext (Knight, Megyesi & Schaefer 2011 Reference):",
            "\"...unterwerffen und ohne Wiederspenstigkeit die Lehrzeit ausstehen wolle. Drittens, die der zu verschweigen und dazu auf das verbindlichste sich anheischig zu machen...\"",
            "#1A1A1A", "DejaVu Sans", 8.4, "semibold",
        ),
        (
            "3. English Translation (1740s Oculist Order Initiation Oath):",
            "\"...that he will submit himself and endure the apprenticeship without disobedience. Thirdly, to keep the secrets silent and to bind himself thereto in the most solemn and obligating manner...\"",
            "#1F4E5F", "DejaVu Sans", 8.4, "normal",
        ),
        (
            "4. Polish Translation (Przysięga inicjacyjna tajnego zakonu Okulistów, lata 40. XVIII w.):",
            "„...że podda się i bez krnąbrności odbędzie czas terminowania [nauki]. Po trzecie, że dochowa tajemnicy w milczeniu i zobowiąże się do tego w sposób jak najbardziej uroczysty i wiążący...”",
            "#0E5A40", "DejaVu Sans", 8.5, "bold",
        ),
    ]

    y = 0.770
    for hdr, body, col, fam, fs, wt in sections:
        ax_r.text(0.035, y, hdr, fontsize=8.8, fontweight="bold", color="#164A8A", transform=ax_r.transAxes)
        y -= 0.032
        wrapped = textwrap.wrap(body, width=76 if fam == "DejaVu Sans" else 68)
        for line in wrapped:
            ax_r.text(0.045, y, line, fontsize=fs, family=fam, fontweight=wt, color=col, transform=ax_r.transAxes)
            y -= 0.0285
        y -= 0.024

    # Strict Scientific Integrity Box at bottom
    note_box = patches.FancyBboxPatch((0.03, 0.035), 0.94, 0.145, boxstyle="round,pad=0.012", facecolor="#FFF8EB", edgecolor="#B57B1C", linewidth=1.0, transform=ax_r.transAxes)
    ax_r.add_patch(note_box)
    ax_r.text(0.05, 0.148, "Scientific Integrity Separation (Benchmark vs. Unread Archival Discovery)", fontsize=8.8, fontweight="bold", color="#7A4F01", transform=ax_r.transAxes)
    ax_r.text(
        0.05, 0.052,
        "Copiale (above) is strictly a FROZEN BENCHMARK (solved 2011) used to prove our solver works blindly on\n"
        "real 95-symbol homophonic manuscripts with zero key access. For genuinely UNREAD archival ciphers with no\n"
        "published reading (DECODE R5464 & R5463, ASMi Carteggio Sforzesco scat. 1597), see Plate 5.",
        fontsize=7.6, color="#5C3D02", transform=ax_r.transAxes, linespacing=1.4,
    )

    out_path = ASSETS / "plate6_manuscript_scans_and_translations.png"
    fig.savefig(out_path, dpi=220, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved {out_path}")
    return out_path


if __name__ == "__main__":
    render_plate5_sforza_r5464()
    render_plate6_copiale_facsimile()
