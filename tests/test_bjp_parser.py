from decimal import Decimal
from pathlib import Path

from app.models import ParsedPricelistItem
from app.parsers.bjp import BJPParser

def test_bjp_parser_reads_pricelist():
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/valid_pricelist.xlsx")
  )

  assert items == [
    ParsedPricelistItem(
      supplier_code="ABC123",
      supplier_name="ACETYLCYSTEIN 200 MG 100'S CAPS YARINDO*",
      supplier_unit="BOX",
      hna=Decimal("10000"),
      hna_ppn=Decimal("11000")
    ),
    ParsedPricelistItem(
      supplier_code="DEF456",
      supplier_name="ACITRAL TAB 100'S",
      supplier_unit="BOX",
      hna=Decimal("15000"),
      hna_ppn=Decimal("16500")
    ),
  ]

def test_bjp_parser_keeps_item_when_price_is_empty():
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/empty_price.xlsx")
  )

  item = next(item for item in items if item.supplier_code == "DEF456")

  assert item.hna is None
  assert item.hna_ppn is None

def test_bjp_parser_skips_row_without_supplier_code():
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/invalid_rows.xlsx")
  )

  assert items == [
    ParsedPricelistItem(
      supplier_code="DEF456",
      supplier_name="ACITRAL TAB 100'S",
      supplier_unit="BOX",
      hna=Decimal("15000"),
      hna_ppn=Decimal("16650")
    )
  ]

def test_bjp_parser_skips_row_without_supplier_name():
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/invalid_name.xlsx")
  )

  assert items == [
    ParsedPricelistItem(
      supplier_code="DEF456",
      supplier_name="ACITRAL TAB 100'S",
      supplier_unit="BOX",
      hna=Decimal("15000"),
      hna_ppn=Decimal("16650")
    )
  ]