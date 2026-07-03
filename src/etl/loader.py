from pathlib import Path
from etl.excel_reader import read_csv


def load_all_datasets(data_folder: str):
    """
    Load all CSV files from the specified folder.
    Returns a dictionary of DataFrames.
    """

    data_folder = Path(data_folder)

    datasets = {}

    for file in data_folder.glob("*.csv"):
        print(f"Loading {file.name}...")

        df = read_csv(file)

        datasets[file.stem] = df

        print(f"✓ Rows: {df.shape[0]} | Columns: {df.shape[1]}")

    return datasets