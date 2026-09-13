from decimal import Decimal
from pathlib import Path

from app.models import ParsedPricelistItem
from app.parsers.bjp import BJPParser

FIXTURE_PATH = Path("tests/fixtures/bjp_test.xlsx")

def test_bjp_parser_reads_pricelist():
  parser = BJPParser()

  items = parser.parse(FIXTURE_PATH)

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