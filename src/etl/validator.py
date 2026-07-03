import pandas as pd


class DataValidator:

    def __init__(self):
        self.failures = []

    def add_failure(self, table, rule, severity, message, row=None):
        self.failures.append({
            "table": table,
            "rule": rule,
            "severity": severity,
            "message": message,
            "row": row
        })

    # ----------------------------
    # DQ-01 Primary Key
    # ----------------------------
    def check_primary_key(self, df, table, keys):
        duplicates = df[df.duplicated(subset=keys, keep=False)]

        for idx in duplicates.index:
            self.add_failure(
                table,
                "DQ-01",
                "CRITICAL",
                f"Duplicate Primary Key: {keys}",
                idx
            )

    # ----------------------------
    # DQ-02 Missing Values
    # ----------------------------
    def check_missing_values(self, df, table):

        for col in df.columns:

            missing = df[df[col].isna()]

            for idx in missing.index:

                self.add_failure(
                    table,
                    "DQ-02",
                    "WARNING",
                    f"Missing value in {col}",
                    idx
                )

    # ----------------------------
    # DQ-03 Duplicate Rows
    # ----------------------------
    def check_duplicate_rows(self, df, table):

        dup = df[df.duplicated()]

        for idx in dup.index:

            self.add_failure(
                table,
                "DQ-03",
                "WARNING",
                "Duplicate Row",
                idx
            )

    # ----------------------------
    # DQ-04 Negative Numbers
    # ----------------------------
    def check_negative_numbers(self, df, table):

        numeric = df.select_dtypes(include="number")

        for col in numeric.columns:

            bad = df[df[col] < 0]

            for idx in bad.index:

                self.add_failure(
                    table,
                    "DQ-04",
                    "WARNING",
                    f"Negative value in {col}",
                    idx
                )

    # ----------------------------
    # DQ-05 Empty Strings
    # ----------------------------
    def check_empty_strings(self, df, table):

        text = df.select_dtypes(include="object")

        for col in text.columns:

            bad = df[df[col].astype(str).str.strip() == ""]

            for idx in bad.index:

                self.add_failure(
                    table,
                    "DQ-05",
                    "WARNING",
                    f"Empty string in {col}",
                    idx
                )

    # ----------------------------
    # DQ-06 Empty Dataset
    # ----------------------------
    def check_dataframe_empty(self, df, table):

        if df.empty:

            self.add_failure(
                table,
                "DQ-06",
                "CRITICAL",
                "Dataset is empty"
            )

    # ----------------------------
    # DQ-07 Duplicate Columns
    # ----------------------------
    def check_column_duplicates(self, df, table):

        if len(df.columns) != len(set(df.columns)):

            self.add_failure(
                table,
                "DQ-07",
                "CRITICAL",
                "Duplicate column names"
            )

    # ----------------------------
    # DQ-08 Foreign Key
    # ----------------------------
    def check_foreign_keys(self, child_df, parent_df, child_key, parent_key, table):

        valid = set(parent_df[parent_key])

        invalid = child_df[~child_df[child_key].isin(valid)]

        for idx in invalid.index:

            self.add_failure(
                table,
                "DQ-08",
                "CRITICAL",
                f"Invalid foreign key {child_key}",
                idx
            )

    # ----------------------------
    # DQ-09 Percentage
    # ----------------------------
    def check_percentage_columns(self, df, table):

        for col in df.columns:

            if "pct" in col.lower():

                invalid = df[(df[col] < -100) | (df[col] > 100)]

                for idx in invalid.index:

                    self.add_failure(
                        table,
                        "DQ-09",
                        "WARNING",
                        f"Percentage out of range {col}",
                        idx
                    )

    # ----------------------------
    # DQ-10 Date
    # ----------------------------
    def check_date_columns(self, df, table):

        for col in df.columns:

            if "date" in col.lower():

                try:
                    pd.to_datetime(df[col])

                except Exception:

                    self.add_failure(
                        table,
                        "DQ-10",
                        "WARNING",
                        f"Invalid date column {col}"
                    )

    def export(self, path):

        pd.DataFrame(self.failures).to_csv(path, index=False)

        print(f"\nValidation report saved to {path}")