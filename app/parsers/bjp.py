from decimal import Decimal
from pathlib import Path

import pandas as pd

from app.models import ParsedPricelistItem

def _to_decimal(value) -> Decimal | None:
  if pd.isna(value):
    return None

  return Decimal(str(value))

REQUIRED_HEADER = {
  "kode item",
  "nama item",
  "merk",
  "satuan",
  "hna",
  "hna+ppn"
}

class BJPParser:
  def parse(self, file_path: Path) -> list[ParsedPricelistItem]:
    dataframe = pd.read_excel(
      file_path,
      header = 1
    )

    dataframe.columns = dataframe.columns.map(
      lambda column: column.strip().lower().replace(".", "")
    )

    missing_headers = sorted(REQUIRED_HEADER - set(dataframe.columns))

    if missing_headers:
      raise ValueError(
        f"Missing required headers: {', '.join(missing_headers)}"
      )
    
    items = []

    for _, row in dataframe.iterrows():
      if pd.isna(row["kode item"]):
        continue

      if pd.isna(row["nama item"]):
        continue

      if pd.isna(row["merk"]):
        continue

      if pd.isna(row["satuan"]):
        continue
      
      item = ParsedPricelistItem(
        supplier_code=row["kode item"],
        supplier_name=row["nama item"],
        supplier_unit=row["satuan"],
        hna=_to_decimal(row["hna"]),
        hna_ppn=_to_decimal(row["hna+ppn"])
      )

      items.append(item)

    return items