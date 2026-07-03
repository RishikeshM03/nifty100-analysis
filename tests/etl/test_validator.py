import pandas as pd

from etl.validator import DataValidator


def test_duplicate_pk():

    df = pd.DataFrame({
        "id": [1, 1, 2]
    })

    validator = DataValidator()

    validator.check_primary_key(
        df,
        "test",
        ["id"]
    )

    assert len(validator.failures) > 0


def test_missing_values():

    df = pd.DataFrame({
        "name": ["A", None]
    })

    validator = DataValidator()

    validator.check_missing_values(
        df,
        "test"
    )

    assert len(validator.failures) > 0


def test_empty_dataframe():

    df = pd.DataFrame()

    validator = DataValidator()

    validator.check_dataframe_empty(
        df,
        "test"
    )

    assert len(validator.failures) == 1