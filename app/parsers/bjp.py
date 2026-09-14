from decimal import Decimal
from pathlib import Path

import pandas as pd

from app.models import ParsedPricelistItem

def _to_decimal(value) -> Decimal | None:
  if pd.isna(value):
    return None

  return Decimal(str(value))

class BJPParser:
  def parse(self, file_path: Path) -> list[ParsedPricelistItem]:
    dataframe = pd.read_excel(
      file_path,
      header = 1
    )

    items = []

    for _, row in dataframe.iterrows():
      if pd.isna(row["Kode Item"]):
        continue

      if pd.isna(row["Nama Item"]):
        continue

      item = ParsedPricelistItem(
        supplier_code=row["Kode Item"],
        supplier_name=row["Nama Item"],
        supplier_unit=row["Satuan"],
        hna=_to_decimal(row["HNA"]),
        hna_ppn=_to_decimal(row["HNA+PPN"])
      )

      items.append(item)

    return items