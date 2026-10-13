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