from dataclasses import dataclass
from decimal import Decimal

@dataclass
class ParsedPricelistItem:
  supplier_code: str
  supplier_name: str
  supplier_unit: str
  hna: Decimal | None
  hna_ppn: Decimal | None

@dataclass
class NormalizedPricelistItem:
  supplier_code: str
  supplier_name: str
  supplier_unit: str
  hna: Decimal | None
  hna_ppn: Decimal | None

@dataclass
class ParsedPharmacyItem:
  source_item_id: int
  source_code: str | None
  source_name: str
  stock_unit: str | None
  stock_quantity: Decimal | None