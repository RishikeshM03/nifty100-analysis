import pandas as pd


def normalize_year(value):
    """
    Convert different year formats to integer.
    """

    if pd.isna(value):
        return None

    value = str(value).strip()

    value = value.replace("FY", "")
    value = value.replace(".0", "")

    return int(value)


def normalize_text(value):
    """
    Remove leading/trailing spaces.
    """

    if pd.isna(value):
        return None

    return str(value).strip()


def normalize_category(value):
    """
    Standardize category names.
    """

    if pd.isna(value):
        return None

    return str(value).strip().title()


def normalize_percentage(value):
    """
    Convert percentage values to float.
    """

    if pd.isna(value):
        return None

    value = str(value).replace("%", "").strip()

    return float(value)

def normalize_ticker(value):
    """
    Normalize ticker/symbol names.
    Example:
        ' reliance ' -> 'RELIANCE'
        'tcs' -> 'TCS'
    """

    if pd.isna(value):
        return None

    return str(value).strip().upper()
