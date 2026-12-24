# Abraham Plata Mexican military telegram (three-layer key, 139 entries)
<!-- year: 1879 -->
<!-- read: 74.1% -->

![74.1%](../../../assets/progress/p0741.svg)

- **Group / Grupa:** Americas & Modern Ciphers (1871–1944) (*Ameryki i szyfry nowożytne/XX w. (1871–1944)*)
- **Type / Typ:** Key recovery / reading (*Odzyskanie klucza / odczyt i uzupełnienia*)
- **Upstream PR(s):** CypherSolver catalogue `#11499` · [dbourdeau/cyphersolver#3436](https://github.com/dbourdeau/cyphersolver/pull/3436) (`open`)
- **Local files (transcription, key, scripts, reading):** [`cyphersolver_targets/americas-modern/plata1879/`](../../../cyphersolver_targets/americas-modern/plata1879/)

## Summary & Notes

**Upstream title:** plata1879 (cat. 11499): three-layer key (139 entries) from companion slips and partial decode of Abraham Plata telegram (20/27 tokens)

<!-- claude-projects-attribution: {"github_login":"KubaFracek"} -->
_Requested by **Kubafracek** · [project thread](https://claude.ai/code/project/chan_019RVbgDfVBbq6RWx8D69h4n?thread=cmsg_019RVbgDfVBbq6RWx8D69h4nEwuLEiWa77LjxqQQwAowJn)_

**Update, 24 December 2026:** revised after the review. The figures in the original summary below are replaced by these: 8 of 12 cipher words have a value (7 confirmed, *recibió* probable), 23 of 28 cipher tokens confirmed (24 with 1568), key of 251 entries from 24 telegram and slip pairs. Still open: 1706, 1941, `aldama`, 801. The state stays "decoded, not read". Details are in the comment of the same date and in `NOTES.md`. This revision was made with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz.

### Summary

Partial decode and **139-entry three-layer key reconstruction** for **catalogue #11499** (`targets/plata1879/`): **Abraham Plata (Morelia) to the Secretary of War, 13 February 1879** (`AHSEDENA, Fondo Operaciones Militares, exp. XI/481.4/11959`, PDF p. 21).

- **Method:** `key recovered based on adjacent plaintext` · `outcome.class: not read` (`texts[].state: decoded, not read`) — honest stopping point because 5 codebook entries on p. 21 (`1706`, `1941`, `1568`, `aldama`, `801`) are unattested in any companion decipherment slip in the 179-page folder.
- **No duplicate key in repo:** Checked all 1878–1879 Mexican AHSEDENA targets (`canales1878`, `diezgutierrez1878`, `diezgutierrez1878b`, `enriquez1879`, `mierteran1879`, `patino1878`, `trevino1878`, `trevino1879`); none share Plata's three-layer mixed cipher.
- **Key recovered (`key.tsv`, 139 entries) from ~20 companion Abraham Plata telegrams with 1879 War Ministry decipherment slips inside `SEDENA_AH_XI_481_4_11959.pdf`:**
  1. **`num_letter` (26 entries):** `132–160` shifted Spanish alphabet (`c=132, ch=133, a=134, b=135, f–z=136–158, d=159, e=160`).
  2. **`rev_letter` (23 entries):** Reversed Spanish alphabet (`ll=r, ch=e, y=c, d=d, z=b, w=a, ...`), verified on pp. 53, 131, 144, 152 and completing `recorrió` on p. 21.
  3. **`code_word` (55 entries):** 47 confirmed words (`quintar=que`, `cimbra=Coronel`, `linage/linaje=los`, etc.) + 8 tentative unit/inflection markers (`<n> centavos`, `arrobas`, `quintales`).
  4. **`code_num` (35 entries):** Alphabetical ~170–1,950 codebook (`507=Distrito`, `779=Gobernador`, `822=hoy`, etc.).
- **Exact p. 21 decode (`decode.py`):**
  - **20 / 27 cipher tokens firmly decoded (74.1%)** (`22 / 27 = 81.5%` counting tentative `15 centavos`); **6 / 11 cipher words firmly read (`54.5%`)**: `que`, `remitió`, `Coronel`, `los`, `Distritos`, `recorrió`.
  - Raw decryption: `Dignese U decirme [1706] [1941] [1568] [15 centavos:(-ó_3sg_pret?)] [aldama] {que} r e m i t i o {Coronel} [801] de hacer {los} {Distrito} s que r e c o r r i o`
  - Contextual note: PDF p. 20 immediately preceding p. 21 is Col. J. Garibay's 9 Feb 1879 report of returning from the southern districts, and `801` sits alphabetically between `779=Gobernador` and `822=hoy` (kept bracketed `[801]` as unattested).
- **Statistical control (`decode.py`, 10,000 shuffled permutations, `seed=42`):** Pairwise alphabetical concordance across 23 confirmed `code_num` entries = **0.9444** vs. null `0.5002 ± 0.0751` (max `0.7698`), **`z = +5.92`, `p = 0.00010`**, with **zero cross-letter inversions**.

### Files added (`targets/plata1879/`)

- `transcription.txt`, `key.tsv`, `decode.py`, `decryption.txt`, `reading.md`, `translation_en.md`, `validation.tsv`, `NOTES.md`, `profile.json`, `WORKLOG.md`

### Local checks run

- `python docs/_check_profile.py plata1879` → **`result: valid, 0 unknown field(s)`**
- `python docs/_check_terms.py plata1879` → **`0 hit(s)`**
- `python docs/_check_reading.py plata1879` → clean (`[decoded, not read]`, `tr=y`, `es reading`)
- `_texts.reading_problems('plata1879', p)` → **`([], [])`**

### Images & credits

- **Images:** Publicly accessible Memórica México / AHSEDENA digitisation (`https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11959.pdf`), linked only (no PDFs/images committed).
- **Credit:** Jakub Frąckiewicz (`@KubaFracek`, `kubafracek`), assisted by Gemini (Google DeepMind), with credits for `bourdeau` (`new cipher`) and `contemporary` (`key or decipherment used`).


🤖 Generated with [Claude Code](https://claude.com/claude-code)
