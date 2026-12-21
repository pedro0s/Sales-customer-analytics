-- 1. Monthly revenue, profit and order volume
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       COUNT(DISTINCT order_id) AS orders
FROM sales
GROUP BY month
ORDER BY month;

-- 2. Category performance
SELECT category,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       SUM(quantity) AS units_sold
FROM sales
GROUP BY category
ORDER BY revenue DESC;

-- 3. Regional performance
SELECT region,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       COUNT(DISTINCT order_id) AS orders
FROM sales
GROUP BY region
ORDER BY profit DESC;

-- 4. Top 10 customers by revenue
SELECT customer_id,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY customer_id
ORDER BY revenue DESC
LIMIT 10;

-- 5. Channel contribution
SELECT channel,
       ROUND(SUM(revenue), 2) AS revenue,
       ROUND(100.0 * SUM(revenue) / (SELECT SUM(revenue) FROM sales), 2) AS revenue_share_pct
FROM sales
GROUP BY channel
ORDER BY revenue DESC;
