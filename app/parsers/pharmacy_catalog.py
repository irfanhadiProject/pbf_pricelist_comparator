import pandas as pd

from pathlib import Path

from app.models import ParsedPharmacyItem

class PharmacyCatalogParser:
  def parse(self, file_path: Path) -> list[ParsedPharmacyItem]:
    dataframe = pd.read_excel(file_path)

    items = []

    for _, row in dataframe.iterrows():
      item = ParsedPharmacyItem(
        source_item_id = int(row["ID"]),
        source_code = row["Kode barang"],
        source_name = row["Barang"],
        stock_unit = row["Satuan"],
        stock_quantity = row["Stok"],
      )

      items.append(item)

    return items