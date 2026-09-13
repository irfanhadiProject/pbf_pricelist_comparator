import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "pharmacy.db"

def get_connection() -> sqlite3.Connection:
  connection = sqlite3.connect(DATABASE_PATH)
  connection.execute("PRAGMA foreign_keys = ON")
  return connection