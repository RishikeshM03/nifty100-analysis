from pathlib import Path
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Database
DATABASE_PATH = BASE_DIR / os.getenv("DATABASE_PATH")

# Data folders
RAW_DATA_DIR = BASE_DIR / os.getenv("RAW_DATA_DIR")
PROCESSED_DATA_DIR = BASE_DIR / os.getenv("PROCESSED_DATA_DIR")
OUTPUT_DIR = BASE_DIR / os.getenv("OUTPUT_DIR")

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")