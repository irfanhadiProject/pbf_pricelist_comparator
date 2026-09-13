PRAGMA foreign_keys = ON;

CREATE TABLE suppliers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  code TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE catalog_sources (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  type TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE products (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  generic_name TEXT,
  brand TEXT,
  manufacturer TEXT,
  strength_value REAL,
  strength_unit TEXT,
  dosage_form TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE purchase_items (
  id INTEGER PRIMARY KEY,
  product_id INTEGER NOT NULL,
  purchase_unit TEXT NOT NULL,
  pack_quantity REAL,
  pack_unit TEXT,
  pack_description TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE pharmacy_items (
  id INTEGER PRIMARY KEY,
  source_id INTEGER NOT NULL,
  source_code TEXT, 
  stock_unit TEXT,
  stock_quantity REAL,
  purchase_item_id INTEGER,
  FOREIGN KEY (source_id) REFERENCES catalog_sources(id),
  FOREIGN KEY (purchase_item_id) REFERENCES purchase_item(id)
);

CREATE TABLE suppliers_products (
  id INTEGER PRIMARY KEY,
  supplier_id INTEGER NOT NULL,
  supplier_code TEXT NOT NULL,
  supplier_name TEXT NOT NULL,
  supplier_unit TEXT NOT NULL,
  purchase_item_id INTEGER,
  FOREIGN KEY (supplier_id) REFERENCES suppliers(id),
  FOREIGN KEY (purchase_item_id) REFERENCES purchase_item(id)
);

CREATE TABLE pricelist_imports (
  id INTEGER PRIMARY KEY,
  supplier_id INTEGER NOT NULL,
  supplier_code TEXT NOT NULL,
  supplier_name TEXT NOT NULL,
  supplier_unit TEXT NOT NULL,
  purchase_item_id INTEGER,
  FOREIGN KEY (supplier_id) REFERENCES supplier(id),
  FOREIGN KEY (purchase_item_id) REFERENCES purchase_items(id)
);

CREATE TABLE pricelist_imports (
  id INTEGER PRIMARY KEY,
  supplier_product_id INTEGER NOT NULL,
  pricelist_import_id INTEGER NOT NULL,
  hna REAL,
  hna_ppn REAL,
  FOREIGN KEY (supplier_product_id) REFERENCES supplier_products(id),
  FOREIGN KEY (pricelist_import_id) REFERENCES pricelist_imports(id)
);
