import pytest
from pathlib import Path

from app.database import get_connection
from app.migrate import (
  ensure_migration_table,
  get_applied_migrations,
  get_migration_files,
  get_pending_migrations,
  run_migration
)

def test_initial_migration_is_applied(tmp_path: Path):
  database_path = tmp_path / "test.db"

  ensure_migration_table(database_path)

  assert get_applied_migrations(database_path)  == set()

  migration_file = get_migration_files()[0]

  run_migration(migration_file, database_path)

  applied_migrations = get_applied_migrations(database_path)

  assert applied_migrations == {"001"}

  with get_connection(database_path) as connection:
    rows = connection.execute(
      """
      SELECT name
      FROM sqlite_master
      WHERE type = 'table'
      """
    ).fetchall()

  table_names = {row[0] for row in rows}

  assert "products" in table_names
  assert "purchase_items" in table_names
  assert "schema_migrations" in table_names

def test_applied_migration_is_not_run_again(tmp_path: Path):
  database_path = tmp_path / "test.db"

  ensure_migration_table(database_path)

  migration_file = get_migration_files()[0]

  run_migration(migration_file, database_path)

  applied_migrations = get_applied_migrations(database_path)

  assert "001" in applied_migrations

def test_already_applied_migration_is_not_pending():
  migration_files = get_migration_files()

  pending_migrations = get_pending_migrations(
    migration_files,
    {"001"}
  )

  assert pending_migrations == []

def test_unapplied_migration_is_pending():
  migration_files = get_migration_files()

  pending_migrations = get_pending_migrations(
    migration_files,
    set()
  )

  assert len(pending_migrations) == 1
  assert pending_migrations[0].name == "001_initial_schema.sql"

def test_failed_migratio_is_rolled_back(tmp_path: Path):
  database_path = tmp_path / "test.db"

  ensure_migration_table(database_path)

  migration_file = tmp_path / "002_failed_migration.sql"
  migration_file.write_text(
    """
    CREATE TABLE temporary_table (
      id INTEGER PRIMARY KEY
    );

    THIS IS INVALID SQL;
    """,
    encoding="utf-8"
  )

  with pytest.raises(Exception):
    run_migration(migration_file, database_path)

  with get_connection(database_path) as connection:
    rows = connection.execute(
      """
      SELECT name
      FROM sqlite_master
      WHERE type = 'table'
      """
    ).fetchall()

    table_names = {row[0] for row in rows}

  assert "temporary_table" not in table_names
  assert get_applied_migrations(database_path) == set()
