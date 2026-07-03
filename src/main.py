from etl.loader import load_all_datasets
from etl.validator import DataValidator

# Load all datasets
datasets = load_all_datasets("data/raw")

validator = DataValidator()

# Primary Keys
primary_keys = {
    "01_fund_master": ["amfi_code"],
    "02_nav_history": ["amfi_code", "date"],
    "03_aum_by_fund_house": ["date", "fund_house"],
    "04_monthly_sip_inflows": ["month"],
    "05_category_inflows": ["month", "category"],
    "06_industry_folio_count": ["month"],
    "07_scheme_performance": ["amfi_code"],
    "08_investor_transactions": ["investor_id"],
    "09_portfolio_holdings": ["amfi_code", "stock_symbol", "portfolio_date"],
    "10_benchmark_indices": ["date", "index_name"],
}

# Run common validations
for table, df in datasets.items():

    validator.check_dataframe_empty(df, table)

    validator.check_primary_key(
        df,
        table,
        primary_keys[table]
    )

    validator.check_missing_values(df, table)

    validator.check_duplicate_rows(df, table)

    validator.check_negative_numbers(df, table)

    validator.check_empty_strings(df, table)

    validator.check_column_duplicates(df, table)

    validator.check_percentage_columns(df, table)

    validator.check_date_columns(df, table)

# Foreign Key Checks
fund_master = datasets["01_fund_master"]

validator.check_foreign_keys(
    datasets["02_nav_history"],
    fund_master,
    "amfi_code",
    "amfi_code",
    "02_nav_history"
)

validator.check_foreign_keys(
    datasets["07_scheme_performance"],
    fund_master,
    "amfi_code",
    "amfi_code",
    "07_scheme_performance"
)

validator.check_foreign_keys(
    datasets["08_investor_transactions"],
    fund_master,
    "amfi_code",
    "amfi_code",
    "08_investor_transactions"
)

validator.check_foreign_keys(
    datasets["09_portfolio_holdings"],
    fund_master,
    "amfi_code",
    "amfi_code",
    "09_portfolio_holdings"
)

# Export validation report
validator.export("data/output/validation_failures.csv")

print("\nValidation Completed Successfully!")