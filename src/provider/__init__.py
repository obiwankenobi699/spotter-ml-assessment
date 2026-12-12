# src/provider/__init__.py
from .paths import DATA_DIR, ROOT_DIR
from .dataset import load_train, load_validation

__all__ = ["DATA_DIR", "ROOT_DIR", "load_train","load_validation"]
