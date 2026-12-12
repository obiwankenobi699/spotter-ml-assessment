from pathlib import Path
ROOT_DIR = Path(__file__).parent.parent.parent
print(ROOT_DIR)
DATA_DIR = ROOT_DIR / 'data'
print(DATA_DIR)