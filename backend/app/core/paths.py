import os
from pathlib import Path

# Assuming backend/app/core/paths.py, project root is 3 levels up
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent

CONFIG_DIR = PROJECT_ROOT / "config"
LOGS_DIR = PROJECT_ROOT / "logs"
ASSETS_DIR = PROJECT_ROOT / "assets"
DATABASE_DIR = PROJECT_ROOT / "backend" / "app" / "database"
STORAGE_DIR = PROJECT_ROOT / "backend" / "app" / "storage"

# Ensure essential directories exist
for directory in [LOGS_DIR, DATABASE_DIR, STORAGE_DIR]:
    os.makedirs(directory, exist_ok=True)
