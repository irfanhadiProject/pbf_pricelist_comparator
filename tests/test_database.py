from app.database import get_connection

def test_database_has_expected_tables():
  with get_connection() as connection:
    rows = connection.execute(
      """
      SELECT name
      FROM sqlite_master
      WHERE type = 'table'
      ORDER BY name
      """
    ).fetchall()

    table_names = {row[0] for row in rows}

    expected_tables = {
      "suppliers",
      "catalog_sources",
      "products",
      "purchase_items",
      "pharmacy_items",
      "supplier_products",
      "pricelist_imports",
      "pricelist_items",
    }

  print("Actual tables:", table_names)
  print("Missing tables:", expected_tables - table_names)

  assert expected_tables.issubset(table_names)