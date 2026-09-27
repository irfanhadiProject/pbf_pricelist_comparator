import pytest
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

def test_bjp_parser_skips_row_without_brand():
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/invalid_brand.xlsx")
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

def test_bjp_parser_skips_row_without_supplier_unit():
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/invalid_unit.xlsx")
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

def test_bjp_parser_rejects_changed_header():
  parser = BJPParser()

  with pytest.raises(ValueError):
    parser.parse(
      Path("tests/fixtures/bjp/invalid_header.xlsx")
    )

def test_bjp_parser_accepts_whitespace_in_header():
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/header_with_whitespace.xlsx")
  )

  assert len(items) == 2

def test_bjp_parser_rejects_missing_header():
  parser = BJPParser()

  with pytest.raises(ValueError):
    parser.parse(
      Path("tests/fixtures/bjp/missing_header.xlsx")
    )

def test_bjp_parser_allow_additional_header():
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/additional_column.xlsx")
  )

  assert len(items) == 2

@pytest.mark.parametrize(
  "attribute, expected",
  [
    ("supplier_code", "ABC123"),
    ("supplier_name", "ACETYLCYSTEIN 200 MG 100'S CAPS"),
    ("supplier_unit", "BOX")
  ]
)

def test_bjp_parser_trims_surrounding_whitespace(
  attribute,
  expected,
):
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp/whitespace_required_field.xlsx")
  )

  assert len(items) == 1

  item = items[0]

  assert getattr(item, attribute) == expected

@pytest.mark.parametrize(
  "fixture_name",
  [
    "whitespace_only_code.xlsx",
    "whitespace_only_name.xlsx",
    "whitespace_only_brand.xlsx",
    "whitespace_only_unit.xlsx"
  ]
)

def test_bjp_parser_skips_row_with_whitespace_only_required_field(
  fixture_name
):
  parser = BJPParser()

  items = parser.parse(
    Path("tests/fixtures/bjp") / fixture_name
  )

  assert items == [
    ParsedPricelistItem(
      supplier_code="DEF456",
      supplier_name="ACETYLCYSTEIN 200 MG 100'S CAPS",
      supplier_unit="BOX",
      hna=Decimal("10000"),
      hna_ppn=Decimal("11100")
    )
  ]

@pytest.mark.parametrize(
  "fixture_name",
  [
    "non_numeric_hna.xlsx",
    "non_numeric_hna_ppn.xlsx"
  ]
)

def test_bjp_parser_rejects_non_numeric_price(fixture_name):
  parser = BJPParser()

  with pytest.raises(ValueError):
    parser.parse(
      Path("tests/fixtures/bjp") / fixture_name
    )

def test_bjp_parser_rejects_duplicate_header():
  parser = BJPParser()

  with pytest.raises(
    ValueError,
    match="Duplicate headers: kode item",
  ):
    parser.parse(
      Path("tests/fixtures/bjp/duplicate_header.xlsx")
    )