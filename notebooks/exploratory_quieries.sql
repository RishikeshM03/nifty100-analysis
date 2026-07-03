-- Total Schemes
SELECT COUNT(*) FROM fund_master;

-- Total NAV Records
SELECT COUNT(*) FROM nav_history;

-- Total Transactions
SELECT COUNT(*) FROM investor_transactions;

-- Top 10 Funds by Expense Ratio
SELECT scheme_name, expense_ratio_pct
FROM fund_master
ORDER BY expense_ratio_pct DESC
LIMIT 10;

-- Latest NAV
SELECT *
FROM nav_history
ORDER BY date DESC
LIMIT 10;

-- Category-wise Fund Count
SELECT category, COUNT(*)
FROM fund_master
GROUP BY category;

-- Fund Houses
SELECT fund_house, COUNT(*)
FROM fund_master
GROUP BY fund_house
ORDER BY COUNT(*) DESC;

-- Average Expense Ratio
SELECT AVG(expense_ratio_pct)
FROM fund_master;

-- Highest AUM
SELECT scheme_name, aum_crore
FROM scheme_performance
ORDER BY aum_crore DESC
LIMIT 10;

-- Benchmark Count
SELECT index_name, COUNT(*)
FROM benchmark_indices
GROUP BY index_name;
