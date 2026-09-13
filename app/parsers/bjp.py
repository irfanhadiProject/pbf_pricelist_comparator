from pathlib import Path

import pandas as pd
from app.models import ParsedPricelistItem

class BJPParser:
  def parse(self, file_path: Path) -> list[ParsedPricelistItem]:
    dataframe = pd.read_excel(
      file_path,
      header = 1
    )

    items = []

    for _, row in dataframe.iterrows():
      item = ParsedPricelistItem(
        supplier_code=row["Kode Item"],
        supplier_name=row["Nama Item"],
        supplier_unit=row["Satuan"],
        hna=row["HNA"],
        hna_ppn=row["HNA+PPN"]
      )

      items.append(item)

    return items