import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "experiments" / "exp41_leyva_1529"
spec = importlib.util.spec_from_file_location("exp41", HERE / "run.py")
exp41 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exp41)


def test_split():
    assert exp41.split("t5") == ("t", "5")
    assert exp41.split("n''") == ("n", "''")
    assert exp41.split("y+") == ("y", "+")
    assert exp41.split("=:") == ("=:", "")


def test_numbers_are_fixed_per_shape():
    toks = [t for _, r in exp41.read_tokens() for t in r]
    seen = {}
    for t in toks:
        b, m = exp41.split(t)
        if m.isdigit():
            seen.setdefault(b, set()).add(m)
    assert len(toks) == 278
    r5482 = [t for _, r in exp41.read_tokens(HERE / "r5482_tokens.txt") for t in r]
    assert len(r5482) == 316
    assert all(len(v) == 1 for b, v in seen.items() if b != "M87")
