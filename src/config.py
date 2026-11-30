from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
FIGURES_DIR = ROOT_DIR / "figures"

STUDENT_ID_1_LAST3 = 171
STUDENT_ID_2_LAST3 = 159

BASE_SEED = (STUDENT_ID_1_LAST3 + STUDENT_ID_2_LAST3) % 1000

TEST_RATIO = 0.20
VAL_RATIO = 0.20