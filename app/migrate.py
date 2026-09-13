from pathlib import Path
from app.database import get_connection, DATABASE_PATH
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MIGRATIONS_DIR = PROJECT_ROOT / "database" / "migrations"

def get_migration_files() -> list[Path]:
  return sorted(MIGRATIONS_DIR.glob("*.sql"))

def ensure_migration_table(database_path: Path) -> None:
  with get_connection(database_path) as connection:
    connection.execute(
      """
      CREATE TABLE IF NOT EXISTS schema_migrations (
        version TEXT PRIMARY KEY,
        applied_at TEXT NOT NULL
      )
      """
    )

def get_applied_migrations(database_path: Path) -> set[str]:
  with get_connection(database_path) as connection:
    rows = connection.execute(
      """
      SELECT version
      FROM schema_migrations
      """
    ).fetchall()

  return {row[0] for row in rows }

def get_migration_version(migration_file: Path) -> str:
  return migration_file.name.split("_", maxsplit=1)[0]

def run_migration(migration_file: Path, database_path: Path) -> None:
  version = get_migration_version(migration_file)
  sql = migration_file.read_text(encoding="utf-8")
  applied_at = datetime.now(timezone.utc).isoformat()

  with get_connection(database_path) as connection:
    script = f"""
    BEGIN;

    {sql}

    INSERT INTO schema_migrations (version, applied_at)
    VALUES ('{version}', '{applied_at}');

    COMMIT;
    """
    try:
      connection.executescript(script)
    except Exception:
      connection.rollback()
      raise

def get_pending_migrations(
    migration_files: list[Path],
    applied_migrations: set[str]
) -> list[Path]:
  return [
    migration_file
    for migration_file in migration_files
    if get_migration_version(migration_file) not in applied_migrations
  ]

if __name__ == "__main__":
  database_path = DATABASE_PATH

  ensure_migration_table(database_path)

  migration_files = get_migration_files()
  applied_migrations = get_applied_migrations(database_path)

  pending_migrations = get_pending_migrations(
    migration_files,
    applied_migrations
  )

  for migration_file in pending_migrations:
    print(f"Applying migration: {migration_file.name}")
    run_migration(migration_file, database_path)

  if not pending_migrations:
    print("Non pending migrations.")