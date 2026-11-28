CREATE TABLE pharmacy_items_new (
  id INTEGER PRIMARY KEY,
  source_id INTEGER NOT NULL,
  source_item_id INTEGER NOT NULL,
  source_code TEXT,
  source_name TEXT NOT NULL,
  stock_unit TEXT,
  stock_quantity REAL,
  purchase_item_id INTEGER,
  FOREIGN KEY (source_id) REFERENCES catalog_sources(id),
  FOREIGN KEY (purchase_item_id) REFERENCES purchase_items(id),
  UNIQUE (source_id, source_item_id)
);

INSERT INTO pharmacy_items_new (
  id,
  source_id,
  source_code,
  source_name,
  stock_unit,
  stock_quantity,
  purchase_item_id
)
SELECT
  id,
  source_id,
  source_code,
  source_name,
  stock_unit,
  stock_quantity,
  purchase_item_id
FROM pharmacy_items;

DROP TABLE pharmacy_items;

ALTER TABLE pharmacy_items_new
RENAME TO pharmacy_items;