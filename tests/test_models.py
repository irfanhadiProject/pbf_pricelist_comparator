from decimal import Decimal
from app.models import ParsedPricelistItem

def test_parsed_pricelist_item():
  item = ParsedPricelistItem(
    supplier_code="ABC123",
    supplier_name="ACETYLCYSTEIN 200 MG 100'S CAPS YARINDO*",
    supplier_unit="BOX",
    hna=Decimal("10000.00"),
    hna_ppn=Decimal("11000.00")
  )

  assert item.supplier_code == "ABC123"
  assert item.supplier_name == "ACETYLCYSTEIN 200 MG 100'S CAPS YARINDO*"
  assert item.supplier_unit == "BOX"
  assert item.hna == Decimal("10000.00")
  assert item.hna_ppn == Decimal("11000.00")