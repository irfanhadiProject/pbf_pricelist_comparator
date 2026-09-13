import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "pharmacy.db"

def get_connection(database_path: Path = DATABASE_PATH) -> sqlite3.Connection:
  connection = sqlite3.connect(database_path)
  connection.execute("PRAGMA foreign_keys = ON")
  return connection