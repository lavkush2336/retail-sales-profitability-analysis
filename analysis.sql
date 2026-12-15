
-- QUERY: 1. Overall Business Performance

SELECT
    COUNT(*) AS total_order_lines,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        100.0 * SUM(profit) / NULLIF(SUM(sales), 0), 2
    ) AS profit_margin_percent
FROM orders;


-- QUERY: 2. Regional Performance

SELECT
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        100.0 * SUM(profit) / NULLIF(SUM(sales), 0), 2
    ) AS profit_margin_percent
FROM orders
GROUP BY region
ORDER BY total_profit DESC;


-- QUERY: 3. Category and Subcategory Profitability

SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM orders
GROUP BY category, sub_category
ORDER BY total_profit DESC;


-- QUERY: 4. Customer Segment Performance

SELECT
    segment,
    COUNT(DISTINCT order_id) AS unique_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM orders
GROUP BY segment
ORDER BY total_sales DESC;


-- QUERY: 5. Discount Impact on Profitability

SELECT
    CASE
        WHEN discount = 0 THEN 'No discount'
        WHEN discount <= 0.20 THEN 'Low discount (up to 20%)'
        WHEN discount <= 0.40 THEN 'Medium discount (20-40%)'
        ELSE 'High discount (above 40%)'
    END AS discount_band,

    COUNT(*) AS transaction_lines,
    ROUND(AVG(discount) * 100, 2) AS average_discount_percent,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        100.0 * SUM(profit) / NULLIF(SUM(sales), 0), 2
    ) AS profit_margin_percent

FROM orders
GROUP BY discount_band
ORDER BY average_discount_percent;


-- QUERY: 6. Monthly Sales Trends

SELECT
    strftime('%Y-%m', order_date) AS sales_month,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM orders
GROUP BY sales_month
ORDER BY sales_month;
