import os
from medallion_core import get_base_dir

BASE_DIR = get_base_dir(__file__)
DEFAULT_GOLD_DIR = os.path.join(BASE_DIR, ".data", "gold")
DB_PATH = os.path.join(BASE_DIR, ".data", "api_audit.db")
