from functools import lru_cache
import pandas as pd
from src.provider.paths import DATA_DIR


@lru_cache(maxsize=None)
def _read(name: str) -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / name, engine="python", on_bad_lines="skip")


def load_train() -> pd.DataFrame:
    return _read("train-test.csv").copy()


def load_validation() -> pd.DataFrame:
    return _read("validation.csv").copy()