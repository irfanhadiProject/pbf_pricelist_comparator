from app.models import NormalizedPricelistItem, ParsedPricelistItem

class PricelistNormalizer:
  def normalize(self, item: ParsedPricelistItem) -> NormalizedPricelistItem:
    return NormalizedPricelistItem(
      supplier_code=item.supplier_code,
      supplier_name=item.supplier_name.strip().lower(),
      supplier_unit=item.supplier_unit.strip().lower(),
      hna=item.hna,
      hna_ppn=item.hna_ppn
    )