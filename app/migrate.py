from pathlib import Path
from app.database import get_connection

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MIGRATIONS_DIR = PROJECT_ROOT / "database" / "migrations"

def run_migration(migration_file: Path) -> None:
  sql = migration_file.read_text(encoding="utf-8")

  with get_connection() as connection:
    connection.executescript(sql)

if __name__ == "__main__":
  migration_file = MIGRATIONS_DIR / "001_initial_schema.sql"

  run_migration(migration_file)

  print(f"Migration applied: {migration_file.name}")