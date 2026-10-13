from decimal import Decimal
from app.normalizers.pricelist import PricelistNormalizer
from app.models import ParsedPricelistItem, NormalizedPricelistItem

def test_pricelist_normalizer_normalizes_name_and_unit():
  normalizer = PricelistNormalizer()

  item = ParsedPricelistItem(
    supplier_code="ABC123",
    supplier_name=" ACETYLCYSTEIN 200 MG 100'S CAPS YARINDO",
    supplier_unit=" BOX ",
    hna=Decimal("10000"),
    hna_ppn=Decimal("11000")
  )

  result = normalizer.normalize(item)

  assert result == NormalizedPricelistItem(
    supplier_code="ABC123",
    supplier_name="acetylcystein 200 mg 100's caps yarindo",
    supplier_unit="box",
    hna=Decimal("10000"),
    hna_ppn=Decimal("11000")
  )

def test_pricelist_normalizer_collapses_repeated_whitespace():
  normalizer = PricelistNormalizer()

  item = ParsedPricelistItem(
    supplier_code="ABC123",
    supplier_name=" ACETYLCYSTEIN   200 MG   100'S CAPS YARINDO   ",
    supplier_unit=" BOX   BESAR  ",
    hna=Decimal("10000"),
    hna_ppn=Decimal("11000")
  )

  result = normalizer.normalize(item)

  assert result.supplier_name == "acetylcystein 200 mg 100's caps yarindo"
  assert result.supplier_unit == "box besar"