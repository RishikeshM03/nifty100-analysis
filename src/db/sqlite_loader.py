import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("db/nifty100.db")
OUTPUT_PATH = Path("data/output/load_audit.csv")


def load_dataframe(table_name: str, df: pd.DataFrame):

    conn = sqlite3.connect(DB_PATH)

    try:
        df.to_sql(
            table_name,
            conn,
            if_exists="append",
            index=False
        )

        inserted = len(df)
        rejected = 0

    except Exception as e:
        print(f"\nERROR loading table: {table_name}")
        print(type(e).__name__)
        print(e)

        inserted = 0
        rejected = len(df)

    finally:
        conn.close()

    return inserted, rejected


def write_audit(records):
    audit = pd.DataFrame(records)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    audit.to_csv(OUTPUT_PATH, index=False)

    print("\nload_audit.csv created successfully.")