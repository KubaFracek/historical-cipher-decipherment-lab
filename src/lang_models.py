"""Historical character n-gram language models (4-gram dense + 5-gram backoff) and diplomatic lexicons."""

from __future__ import annotations

import json
import math
import pathlib
import re
import unicodedata
from collections import Counter
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

from src import SUPPORTED_LANGUAGES

ALPHA = "abcdefghijklmnopqrstuvwxyz"
CHAR2IDX = {ch: i for i, ch in enumerate(ALPHA)}
V_ALPHA = 26


def normalize_historical_text(text: str, keep_spaces: bool = True) -> str:
    """Historical orthographic normalization: lowercase, expand ligatures, strip diacritics."""
    text = text.lower()
    text = text.replace("ß", "ss").replace("æ", "ae").replace("œ", "oe").replace("ł", "l")
    nfkd = unicodedata.normalize("NFKD", text)
    s = "".join(ch for ch in nfkd if not unicodedata.combining(ch))
    if keep_spaces:
        s = re.sub(r"[^a-z\s]", " ", s)
        return re.sub(r"\s+", " ", s).strip()
    return re.sub(r"[^a-z]", "", s)


def text_to_indices(text: str) -> np.ndarray:
    """Convert normalized a-z string to uint8 array of indices 0..25."""
    clean = normalize_historical_text(text, keep_spaces=False)
    return np.fromiter((ord(c) - 97 for c in clean), dtype=np.uint8, count=len(clean))


class HistoricalLanguageModel:
    """Fast character 1/2/3/4/5-gram language model with interpolated Kneser-Ney-style backoff."""

    def __init__(
        self,
        language: str,
        unigram_logp: np.ndarray,
        bigram_logp: np.ndarray,
        trigram_logp: np.ndarray,
        quadgram_logp: np.ndarray,
        fivegram_keys: np.ndarray,
        fivegram_logp: np.ndarray,
        vocab_words: set[str],
        word_freq: Dict[str, int],
    ) -> None:
        self.language = language
        self.unigram_logp = unigram_logp.astype(np.float32)       # (26,)
        self.unigram_prob = np.exp(self.unigram_logp).astype(np.float32)
        self.bigram_logp = bigram_logp.astype(np.float32)         # (26, 26)
        self.trigram_logp = trigram_logp.astype(np.float32)       # (26^3,)
        self.quadgram_logp = quadgram_logp.astype(np.float32)     # (26^4,)
        self.fivegram_keys = fivegram_keys.astype(np.int32)       # sorted int32 keys
        self.fivegram_logp = fivegram_logp.astype(np.float32)
        self.vocab_words = vocab_words
        self.word_freq = word_freq
        # Word segmentation DP log probabilities
        total_w = max(1, sum(word_freq.values()))
        self._word_logp = {w: math.log(c / total_w) for w, c in word_freq.items()}
        self._unk_base = math.log(0.5 / total_w)

    @classmethod
    def train_from_text(cls, language: str, raw_text: str, max_fivegrams: int = 120_000) -> "HistoricalLanguageModel":
        spaced = normalize_historical_text(raw_text, keep_spaces=True)
        words = [w for w in spaced.split() if len(w) >= 1]
        word_counts = Counter(words)
        top_words = dict(word_counts.most_common(30_000))
        vocab_words = set(top_words.keys())

        idx = text_to_indices(spaced)
        n = len(idx)
        if n < 1000:
            raise ValueError(f"Corpus for {language} too short ({n} chars)")

        # 1-grams
        c1 = np.bincount(idx, minlength=26).astype(np.float64)
        p1 = (c1 + 1.0) / (n + 26.0)
        logp1 = np.log(p1)

        # 2-grams (flat 26*26)
        b_idx = idx[:-1].astype(np.int32) * 26 + idx[1:].astype(np.int32)
        c2 = np.bincount(b_idx, minlength=26 * 26).reshape(26, 26).astype(np.float64)
        # Absolute discounting Kneser-Ney style interpolation
        d2 = 0.75
        row_sum2 = c2.sum(axis=1, keepdims=True)
        n_pos2 = (c2 > 0).sum(axis=1, keepdims=True)
        lam2 = (d2 * n_pos2) / np.maximum(row_sum2, 1.0)
        p2 = np.maximum(c2 - d2, 0.0) / np.maximum(row_sum2, 1.0) + lam2 * p1[None, :]
        p2 = np.clip(p2, 1e-9, 1.0)
        logp2 = np.log(p2)

        # 3-grams (flat 26^3)
        t_ctx = idx[:-2].astype(np.int32) * 26 + idx[1:-1].astype(np.int32)
        t_idx = t_ctx * 26 + idx[2:].astype(np.int32)
        c3 = np.bincount(t_idx, minlength=26**3).reshape(26 * 26, 26).astype(np.float64)
        d3 = 0.75
        row_sum3 = c3.sum(axis=1, keepdims=True)
        n_pos3 = (c3 > 0).sum(axis=1, keepdims=True)
        lam3 = np.where(row_sum3 > 0, (d3 * n_pos3) / np.maximum(row_sum3, 1.0), 1.0)
        # lower-order backoff p2[c_{t-1}, c_t]
        p2_back = np.tile(p2, (26, 1))  # shape (26*26, 26): ctx = c0*26 + c1 -> backoff on c1
        p3 = np.where(row_sum3 > 0, np.maximum(c3 - d3, 0.0) / np.maximum(row_sum3, 1.0), 0.0) + lam3 * p2_back
        p3 = np.clip(p3, 1e-10, 1.0)
        logp3 = np.log(p3).reshape(-1)

        # 4-grams (flat 26^4 = 456,976)
        q_ctx = (idx[:-3].astype(np.int32) * 26 + idx[1:-2].astype(np.int32)) * 26 + idx[2:-1].astype(np.int32)
        q_idx = q_ctx * 26 + idx[3:].astype(np.int32)
        c4 = np.bincount(q_idx, minlength=26**4).reshape(26**3, 26).astype(np.float64)
        d4 = 0.80
        row_sum4 = c4.sum(axis=1, keepdims=True)
        n_pos4 = (c4 > 0).sum(axis=1, keepdims=True)
        lam4 = np.where(row_sum4 > 0, (d4 * n_pos4) / np.maximum(row_sum4, 1.0), 1.0)
        # lower-order backoff p3[(c1*26 + c2), c3]
        p3_2d = p3.reshape(26 * 26, 26)
        p3_back = np.tile(p3_2d, (26, 1))  # shape (26^3, 26)
        p4 = np.where(row_sum4 > 0, np.maximum(c4 - d4, 0.0) / np.maximum(row_sum4, 1.0), 0.0) + lam4 * p3_back
        p4 = np.clip(p4, 1e-11, 1.0)
        logp4 = np.log(p4).reshape(-1)

        # 5-grams (sparse sorted int32 keys: top observed 5-grams with count >= 3)
        f_ctx = q_ctx[:-1] * 26 + idx[3:-1].astype(np.int32)  # 4-char context (0..456975)
        f_full = f_ctx * 26 + idx[4:].astype(np.int32)        # 5-char key (0..11,881,375)
        uniq_f, cnt_f = np.unique(f_full, return_counts=True)
        mask = cnt_f >= 3
        uniq_f = uniq_f[mask]
        cnt_f = cnt_f[mask]
        if len(uniq_f) > max_fivegrams:
            top_order = np.argpartition(cnt_f, -max_fivegrams)[-max_fivegrams:]
            uniq_f = uniq_f[top_order]
            cnt_f = cnt_f[top_order]
            order = np.argsort(uniq_f)
            uniq_f = uniq_f[order]
            cnt_f = cnt_f[order]
        # Compute 5-gram conditional prob with backoff to p4
        ctx_of_f = uniq_f // 26
        next_ch = uniq_f % 26
        # context totals from c4 flat
        c4_flat = c4.reshape(-1)
        ctx_tot = np.maximum(c4_flat[ctx_of_f], cnt_f.astype(np.float64))
        back_q = (ctx_of_f % (26**3)) * 26 + next_ch
        p4_flat = p4.reshape(-1)
        d5 = 0.85
        # Conservative interpolated 5-gram probability
        p5 = np.maximum(cnt_f - d5, 0.0) / ctx_tot + (d5 / np.maximum(ctx_tot, 1.0)) * p4_flat[back_q]
        p5 = np.maximum(p5, p4_flat[back_q] * 0.5)
        logp5 = np.log(np.clip(p5, 1e-11, 1.0))

        return cls(
            language=language,
            unigram_logp=logp1,
            bigram_logp=logp2,
            trigram_logp=logp3,
            quadgram_logp=logp4,
            fivegram_keys=uniq_f,
            fivegram_logp=logp5,
            vocab_words=vocab_words,
            word_freq=top_words,
        )

    def save(self, out_dir: pathlib.Path) -> pathlib.Path:
        out_dir.mkdir(parents=True, exist_ok=True)
        path = out_dir / f"{self.language}_lm.npz"
        # Quantize dense float32 log-probs to int16 (scale * 1000) for compact git-friendly storage (~300 KB)
        np.savez_compressed(
            path,
            unigram_q=np.round(self.unigram_logp * 1000.0).astype(np.int16),
            bigram_q=np.round(self.bigram_logp * 1000.0).astype(np.int16),
            trigram_q=np.round(self.trigram_logp * 1000.0).astype(np.int16),
            quadgram_q=np.round(self.quadgram_logp * 1000.0).astype(np.int16),
            fivegram_keys=self.fivegram_keys.astype(np.int32),
            fivegram_q=np.round(self.fivegram_logp * 1000.0).astype(np.int16),
        )
        lex_path = out_dir / f"{self.language}_lexicon.json"
        lex_path.write_text(json.dumps(self.word_freq, ensure_ascii=False), encoding="utf-8")
        return path

    @classmethod
    def load(cls, language: str, lm_dir: pathlib.Path) -> "HistoricalLanguageModel":
        data = np.load(lm_dir / f"{language}_lm.npz")
        word_freq = json.loads((lm_dir / f"{language}_lexicon.json").read_text(encoding="utf-8"))
        return cls(
            language=language,
            unigram_logp=data["unigram_q"].astype(np.float32) / 1000.0,
            bigram_logp=data["bigram_q"].astype(np.float32) / 1000.0,
            trigram_logp=data["trigram_q"].astype(np.float32) / 1000.0,
            quadgram_logp=data["quadgram_q"].astype(np.float32) / 1000.0,
            fivegram_keys=data["fivegram_keys"].astype(np.int32),
            fivegram_logp=data["fivegram_q"].astype(np.float32) / 1000.0,
            vocab_words=set(word_freq.keys()),
            word_freq=word_freq,
        )

    def score_quadgram_indices(self, idx: np.ndarray) -> float:
        """Mean log-likelihood per character under 4-gram model."""
        n = len(idx)
        if n < 4:
            if n == 0:
                return -10.0
            return float(np.mean(self.unigram_logp[idx]))
        q = ((idx[:-3].astype(np.int32) * 26 + idx[1:-2].astype(np.int32)) * 26 + idx[2:-1].astype(np.int32)) * 26 + idx[3:].astype(np.int32)
        return float(np.mean(self.quadgram_logp[q]))

    def score_fivegram_indices(self, idx: np.ndarray) -> float:
        """Mean log-likelihood per character under 5-gram backoff model."""
        n = len(idx)
        if n < 5:
            return self.score_quadgram_indices(idx)
        q4 = ((idx[1:-3].astype(np.int32) * 26 + idx[2:-2].astype(np.int32)) * 26 + idx[3:-1].astype(np.int32)) * 26 + idx[4:].astype(np.int32)
        base = self.quadgram_logp[q4].copy()
        f5 = (idx[:-4].astype(np.int32) * (26**4)) + q4
        pos = np.searchsorted(self.fivegram_keys, f5)
        in_bounds = pos < len(self.fivegram_keys)
        matched = np.zeros(len(f5), dtype=bool)
        matched[in_bounds] = self.fivegram_keys[pos[in_bounds]] == f5[in_bounds]
        base[matched] = self.fivegram_logp[pos[matched]]
        return float(np.mean(base))

    def score_text(self, text: str, order: int = 5) -> float:
        idx = text_to_indices(text)
        if order == 4:
            return self.score_quadgram_indices(idx)
        return self.score_fivegram_indices(idx)

    def perplexity(self, text: str, order: int = 5) -> float:
        ll = self.score_text(text, order=order)
        return float(math.exp(-ll))

    def segment_and_lexicon_coverage(self, letters: str, max_word_len: int = 16) -> Tuple[str, float, List[str]]:
        """Viterbi word segmentation on spaceless decrypted letters; returns (segmented_text, valid_char_coverage, matched_words)."""
        s = normalize_historical_text(letters, keep_spaces=False)
        n = len(s)
        if n == 0:
            return "", 0.0, []
        dp = [-1e18] * (n + 1)
        back = [0] * (n + 1)
        is_known = [False] * (n + 1)
        dp[0] = 0.0
        for i in range(1, n + 1):
            lim = min(max_word_len, i)
            for L in range(1, lim + 1):
                w = s[i - L : i]
                if w in self._word_logp and (L >= 2 or w in ("a", "e", "i", "o", "u", "y", "z", "w")):
                    cand = dp[i - L] + self._word_logp[w]
                    if cand > dp[i]:
                        dp[i] = cand
                        back[i] = i - L
                        is_known[i] = True
                elif L == 1:
                    # fallback single unknown character with strong penalty
                    cand = dp[i - 1] + self._unk_base - 4.5
                    if cand > dp[i]:
                        dp[i] = cand
                        back[i] = i - 1
                        is_known[i] = False
        words: List[str] = []
        known_chars = 0
        matched_words: List[str] = []
        pos = n
        while pos > 0:
            prev = back[pos]
            w = s[prev:pos]
            words.append(w)
            if is_known[pos] and len(w) >= 3:
                known_chars += len(w)
                matched_words.append(w)
            elif is_known[pos] and len(w) == 2:
                known_chars += len(w)
            pos = prev
        words.reverse()
        matched_words.reverse()
        # merge consecutive 1-char unknown runs for readability
        merged: List[str] = []
        buf = ""
        for w in words:
            if len(w) == 1 and w not in self.vocab_words:
                buf += w
            else:
                if buf:
                    merged.append(buf)
                    buf = ""
                merged.append(w)
        if buf:
            merged.append(buf)
        cov = known_chars / n if n > 0 else 0.0
        return " ".join(merged), round(cov, 4), matched_words


def build_diplomatic_cribs() -> Dict[str, Dict[str, List[str]]]:
    """Curated 15th-19th c. European diplomatic cribs across 6 languages (titles, polities, cities, months, formulas)."""
    return {
        "latin": {
            "titles": ["rex", "regis", "regi", "imperator", "papa", "pontifex", "cardinalis", "dux", "princeps", "comes", "legatus", "orator", "serenissimus", "illustrissimus", "maiestas", "celsitudo", "sanctitas", "dominus", "domini", "magnifici", "excelsi", "episcopus", "nuntius"],
            "polities_cities": ["roma", "venetia", "mediolanum", "florentia", "neapolis", "gallia", "hispania", "germania", "anglia", "polonia", "hungaria", "bohemia", "turca", "imperium", "ecclesia", "senatus", "respublica", "cracovia", "vienna", "parisius", "londinum"],
            "months_dates": ["ianuarius", "februarius", "martius", "aprilis", "maius", "iunius", "iulius", "augustus", "september", "october", "november", "december", "anno", "mense", "die", "kalendas", "idus"],
            "formulas": ["salutem", "commendationem", "litteras", "scripsi", "scripsit", "pace", "bellum", "exercitus", "foedus", "pecunia", "consilium", "secretum", "nuntium", "fidem", "auxilium", "regnum", "civitas"],
        },
        "italian": {
            "titles": ["signore", "signoria", "duca", "principe", "re", "imperatore", "papa", "pontefice", "cardinale", "ambasciatore", "oratore", "nuntio", "monsignore", "illustrissimo", "serenissimo", "magnifico", "eccellenza", "eminenza", "maesta", "santita", "capitano", "marchese", "conte"],
            "polities_cities": ["roma", "venetia", "venezia", "milano", "melano", "firenze", "fiorenza", "siena", "napoli", "genova", "francia", "spagna", "germania", "inghilterra", "polonia", "ungheria", "turchi", "italia", "lombardia", "toscana", "parigi", "vienna", "londra", "madrid"],
            "months_dates": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "decembre", "dicembre", "giorno", "mese", "anno"],
            "formulas": ["lettera", "lettere", "cifra", "pace", "guerra", "esercito", "soldati", "denari", "danari", "negozio", "negotio", "trattato", "lega", "consiglio", "avviso", "risposta", "servitore", "vostra", "nostra", "quello", "questo", "perche", "ancora", "sempre", "molto"],
        },
        "french": {
            "titles": ["roy", "roi", "reine", "empereur", "pape", "cardinal", "duc", "prince", "comte", "marquis", "seigneur", "monsieur", "monseigneur", "majeste", "altesse", "eminence", "excellence", "ambassadeur", "marechal", "ministre", "chancelier", "secretaire", "general"],
            "polities_cities": ["france", "espagne", "angleterre", "allemagne", "empire", "prussia", "prusse", "autriche", "pologne", "russie", "suede", "hollande", "italie", "rome", "paris", "vienne", "londres", "madrid", "berlin", "varsovie", "petersbourg", "haye", "flandre", "navarre", "savoye", "venise"],
            "months_dates": ["janvier", "fevrier", "mars", "avril", "may", "mai", "juin", "juillet", "aoust", "aout", "septembre", "octobre", "novembre", "decembre", "jour", "mois", "annee"],
            "formulas": ["lettre", "chiffre", "depeche", "paix", "guerre", "armee", "troupes", "argent", "subsides", "traite", "alliance", "conseil", "cour", "affaires", "service", "secret", "ennemis", "secours", "nouvelles", "reponse", "votre", "notre", "leurs", "entre", "contre", "pour", "avec", "sans"],
        },
        "german": {
            "titles": ["koenig", "konig", "kaiser", "papst", "kardinal", "herzog", "fuerst", "furst", "prinz", "graf", "freiherr", "herr", "majestaet", "majestat", "hoheit", "durchlaucht", "exzellenz", "gesandter", "minister", "general", "marschall", "kurfuerst", "churfurst"],
            "polities_cities": ["deutschland", "reich", "preussen", "oesterreich", "osterreich", "frankreich", "spanien", "england", "polen", "russland", "schweden", "holland", "italien", "sachsen", "bayern", "hannover", "wien", "berlin", "paris", "london", "dresden", "warschau", "stockholm", "rom"],
            "months_dates": ["januar", "februar", "maerz", "marz", "april", "mai", "juni", "juli", "august", "september", "oktober", "november", "dezember", "tag", "monat", "jahr"],
            "formulas": ["brief", "chiffer", "frieden", "friede", "krieg", "armee", "truppen", "geld", "vertrag", "buendnis", "bundnis", "hof", "rat", "rath", "geheim", "nachricht", "antwort", "dienst", "sache", "feind", "hilfe", "macht", "staat", "welche", "durch", "nicht", "unter", "gegen"],
        },
        "spanish": {
            "titles": ["rey", "reina", "emperador", "papa", "cardenal", "duque", "principe", "conde", "marques", "senor", "majestad", "alteza", "excelencia", "eminencia", "embajador", "ministro", "secretario", "general", "capitan", "gobernador", "virrey"],
            "polities_cities": ["espana", "castilla", "aragon", "francia", "italia", "alemania", "inglaterra", "flandes", "holanda", "portugal", "polonia", "roma", "madrid", "napoles", "milan", "genova", "venecia", "paris", "viena", "londres", "bruselas", "indias"],
            "months_dates": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre", "dia", "mes", "ano"],
            "formulas": ["carta", "cifra", "despacho", "paz", "guerra", "ejercito", "tropas", "dinero", "tratado", "alianza", "consejo", "corte", "negocio", "servicio", "secreto", "enemigo", "socorro", "noticias", "respuesta", "vuestra", "nuestra", "porque", "contra", "sobre", "entre"],
        },
        "polish": {
            "titles": ["krol", "krola", "krolewski", "cesarz", "papiez", "kardynal", "ksiaze", "wojewoda", "kasztelan", "hetman", "kanclerz", "marszalek", "podskarbi", "posel", "biskup", "pan", "panie", "dobrodziej", "mosc", "wasza", "nasza", "wielmozny", "jasnie"],
            "polities_cities": ["polska", "korona", "litwa", "rzeczpospolita", "sejm", "senat", "wojsko", "francya", "francja", "szwecja", "moskwa", "rosja", "prusy", "austria", "turcja", "wlochy", "rzym", "warszawa", "krakow", "wilno", "gdansk", "lwow", "wieden", "paryz", "petersburg", "berlin"],
            "months_dates": ["styczen", "luty", "marzec", "kwiecien", "maj", "czerwiec", "lipiec", "sierpien", "wrzesien", "pazdziernik", "listopad", "grudzien", "dzien", "miesiac", "rok"],
            "formulas": ["list", "cyfra", "pokoj", "wojna", "wojsko", "pieniadze", "traktat", "przymierze", "rada", "dwor", "sprawa", "sekret", "nieprzyjaciel", "pomoc", "nowiny", "odpowiedz", "sluzba", "przez", "ktory", "ktora", "wszystko", "tylko", "bardzo", "teraz", "gdzie"],
        },
    }


def load_all_language_models(lm_dir: pathlib.Path) -> Dict[str, HistoricalLanguageModel]:
    return {lang: HistoricalLanguageModel.load(lang, lm_dir) for lang in SUPPORTED_LANGUAGES}
