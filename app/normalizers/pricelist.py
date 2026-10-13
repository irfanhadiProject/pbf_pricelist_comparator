import re
from app.models import NormalizedPricelistItem, ParsedPricelistItem

def _normalize_text(value: str) -> str: 
  return re.sub(r"\s+",  " ", value).strip().lower()

class PricelistNormalizer:
  def normalize(self, item: ParsedPricelistItem) -> NormalizedPricelistItem:
    return NormalizedPricelistItem(
      supplier_code=item.supplier_code,
      supplier_name=_normalize_text(item.supplier_name),
      supplier_unit=_normalize_text(item.supplier_unit),
      hna=item.hna,
      hna_ppn=item.hna_ppn
    )