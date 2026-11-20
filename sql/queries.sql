
-- 1. Top 5 schemes by AUM
SELECT
    scheme_name,
    fund_house,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;


-- 2. Average NAV by month
SELECT
    strftime('%Y-%m', date) AS nav_month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY nav_month
ORDER BY nav_month;


-- 3. SIP Year-over-Year growth
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM fact_sip_inflows
WHERE yoy_growth_pct IS NOT NULL
ORDER BY month;


-- 4. Investor transactions by state
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. Schemes with expense ratio below 1%
SELECT
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct ASC;


-- 6. Top 5 schemes by 3-year returns
SELECT
    scheme_name,
    return_3yr_pct
FROM fact_performance
ORDER BY return_3yr_pct DESC
LIMIT 5;


-- 7. Monthly SIP inflow trend
SELECT
    month,
    sip_inflow_crore,
    active_sip_accounts_crore
FROM fact_sip_inflows
ORDER BY month;


-- 8. Net inflows by mutual fund category
SELECT
    category,
    ROUND(SUM(net_inflow_crore), 2) AS total_net_inflow
FROM fact_category_inflows
GROUP BY category
ORDER BY total_net_inflow DESC;


-- 9. Top 10 sectors by portfolio market value
SELECT
    sector,
    ROUND(SUM(market_value_cr), 2) AS total_market_value
FROM fact_portfolio_holdings
GROUP BY sector
ORDER BY total_market_value DESC
LIMIT 10;


-- 10. Latest AUM by fund house
SELECT
    fund_house,
    date,
    aum_crore,
    num_schemes
FROM (
    SELECT
        fund_house,
        date,
        aum_crore,
        num_schemes,
        ROW_NUMBER() OVER (
            PARTITION BY fund_house
            ORDER BY date DESC
        ) AS row_num
    FROM fact_aum
)
WHERE row_num = 1
ORDER BY aum_crore DESC;
