import os
from medallion_core import get_base_dir

BASE_DIR = get_base_dir(__file__)
DEFAULT_SILVER_DIR = os.path.join(BASE_DIR, ".data", "silver")
DEFAULT_GOLD_DIR = os.path.join(BASE_DIR, ".data", "gold")
