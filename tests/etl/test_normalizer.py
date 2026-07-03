from etl.normaliser import normalize_year
from etl.normaliser import normalize_ticker


def test_year():

    assert normalize_year("2025") == 2025


def test_ticker():

    assert normalize_ticker(" reliance ") == "RELIANCE"