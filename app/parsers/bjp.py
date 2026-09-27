from decimal import Decimal, InvalidOperation
from pathlib import Path

import pandas as pd

from app.models import ParsedPricelistItem

def _to_decimal(value) -> Decimal | None:
  if pd.isna(value):
    return None

  try:
    return Decimal(str(value))
  except InvalidOperation as error:
    raise ValueError(
      f"Invalid price value: {value}"
    ) from error

def _normalize_required_text(value) -> str | None:
  if pd.isna(value):
    return None

  value = value.strip()

  if not value:
    return None
  
  return value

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
      item = self._parse_row(row)

      if item is not None:
        items.append(item)

    return items

  def _parse_row(self, row) -> ParsedPricelistItem | None:
    supplier_code = _normalize_required_text(row["kode item"])
    supplier_name = _normalize_required_text(row["nama item"])
    brand = _normalize_required_text(row["merk"])
    supplier_unit = _normalize_required_text(row["satuan"])

    if (
      supplier_code is None
      or supplier_name is None
      or brand is None
      or supplier_unit is None
    ):
      return None

    return ParsedPricelistItem(
      supplier_code=supplier_code,
      supplier_name=supplier_name,
      supplier_unit=supplier_unit,
      hna=_to_decimal(row["hna"]),
      hna_ppn=_to_decimal(row["hna+ppn"])
    )

