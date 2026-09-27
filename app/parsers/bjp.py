from collections import Counter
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

    # Validate raw header
    raw_headers = pd.read_excel(
      file_path,
      header=None,
      skiprows=1,
      nrows=1
    ).iloc[0].tolist()

    # Normalized header
    normalized_headers = [
      column.strip().lower().replace(".", "")
      for column in raw_headers
    ]

    # Check for duplicate header
    duplicate_headers = sorted(
      header
      for header, count in Counter(normalized_headers).items()
      if count > 1
    )

    if duplicate_headers:
      raise ValueError(
        f"Duplicate headers: {', '.join(duplicate_headers)}"
      )

    # Check required header
    missing_headers = sorted(REQUIRED_HEADER - set(normalized_headers))

    if missing_headers:
      raise ValueError(
        f"Missing required headers: {', '.join(missing_headers)}"
      )

    # Read main data
    dataframe = pd.read_excel(
      file_path,
      header=1
    )

    dataframe.columns = normalized_headers
    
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

