from decimal import Decimal

import pandas as pd

from app.models import ParsedPharmacyItem
from app.parsers.pharmacy_catalog import PharmacyCatalogParser

def test_parse_returns_pharmacy_items_from_excel(tmp_path):
  file_path = tmp_path / "pharmacy_catalog.xlsx"

  data = {
    "ID": [101],
    "Kode barang": ["ABC123"],
    "Barang": ["ACETYLCYSTEINE Kapsul 200 mg, SAMPHARINDO PERDANA"],
    "Stok": [12],
    "Satuan": ["Kapsul"],
  }

  pd.DataFrame(data).to_excel(file_path, index=False)

  parser = PharmacyCatalogParser()
  result = parser.parse(file_path)

  assert len(result) == 1
  assert isinstance(result[0], ParsedPharmacyItem)

  item = result[0]

  assert item.source_item_id == 101
  assert item.source_code == "ABC123"
  assert item.source_name == ("ACETYLCYSTEINE Kapsul 200 mg, SAMPHARINDO PERDANA")
  assert item.stock_quantity == Decimal("12")
  assert item.stock_unit == "Kapsul"
  