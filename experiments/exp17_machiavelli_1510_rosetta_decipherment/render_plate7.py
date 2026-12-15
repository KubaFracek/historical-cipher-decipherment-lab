"""Compatibility entry point for the current Plate 7."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from experiments.exp18_machiavelli_1510.render_plate7 import main


if __name__ == "__main__":
    main()
