import os
from medallion_core import get_base_dir

BASE_DIR = get_base_dir(__file__)
DEFAULT_SOURCES_DIR = os.path.join(BASE_DIR, ".data", "sources")
DEFAULT_BRONZE_DIR = os.path.join(BASE_DIR, ".data", "bronze")
