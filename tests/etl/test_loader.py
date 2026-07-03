from etl.loader import load_all_datasets


def test_load_all_datasets():

    datasets = load_all_datasets("data/raw")

    assert len(datasets) == 10


def test_fund_master_exists():

    datasets = load_all_datasets("data/raw")

    assert "01_fund_master" in datasets


def test_nav_history_exists():

    datasets = load_all_datasets("data/raw")

    assert "02_nav_history" in datasets