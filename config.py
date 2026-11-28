from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = "replace-this-secret-key"
    DATABASE = BASE_DIR / "instance" / "iron_club.sqlite3"
