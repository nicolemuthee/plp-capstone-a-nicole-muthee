-- PesaPap synthetic growth analytics — run after loading cleaned tables into SQLite.
-- Q1 JOIN: chronology-valid transaction value by county.
SELECT u.county, COUNT(t.txn_id) AS transactions, ROUND(SUM(t.amount),2) AS value_kes
FROM users u JOIN transactions t ON t.user_id=u.user_id
WHERE DATE(t.txn_date) >= DATE(u.signup_date)
GROUP BY u.county ORDER BY value_kes DESC;

-- Q2 GROUP BY + HAVING: products with at least 100 valid transactions.
SELECT t.product, COUNT(*) AS txn_count, ROUND(SUM(t.amount),2) AS value_kes
FROM transactions t JOIN users u ON u.user_id=t.user_id
WHERE DATE(t.txn_date) >= DATE(u.signup_date)
GROUP BY t.product HAVING COUNT(*) >= 100 ORDER BY value_kes DESC;

-- Q3 Window function: monthly revenue and month-on-month change.
WITH monthly AS (
 SELECT strftime('%Y-%m',t.txn_date) AS month, SUM(t.amount) AS revenue
 FROM transactions t JOIN users u ON u.user_id=t.user_id
 WHERE DATE(t.txn_date) >= DATE(u.signup_date)
 GROUP BY strftime('%Y-%m',t.txn_date)
)
SELECT month, ROUND(revenue,2) AS revenue_kes,
       ROUND(LAG(revenue) OVER (ORDER BY month),2) AS prior_month_kes,
       ROUND(100.0*(revenue-LAG(revenue) OVER (ORDER BY month)) /
             NULLIF(LAG(revenue) OVER (ORDER BY month),0),2) AS mom_pct
FROM monthly ORDER BY month;

-- Q4 Acquisition channel funnel: registered users and activated users.
SELECT u.acquisition_channel, COUNT(DISTINCT u.user_id) AS registered,
       COUNT(DISTINCT CASE WHEN DATE(t.txn_date)>=DATE(u.signup_date) THEN u.user_id END) AS activated
FROM users u LEFT JOIN transactions t ON t.user_id=u.user_id
GROUP BY u.acquisition_channel ORDER BY registered DESC;

-- Q5 Transaction-size distribution (valid chronology only).
SELECT CASE WHEN t.amount<=1000 THEN 'Small'
            WHEN t.amount<=5000 THEN 'Medium' ELSE 'Large' END AS amount_band,
       COUNT(*) AS txn_count, ROUND(SUM(t.amount),2) AS value_kes
FROM transactions t JOIN users u ON u.user_id=t.user_id
WHERE DATE(t.txn_date)>=DATE(u.signup_date)
GROUP BY amount_band ORDER BY txn_count DESC;

-- Q6 Validation: impossible chronology count.
SELECT COUNT(*) AS pre_signup_transactions
FROM transactions t JOIN users u ON u.user_id=t.user_id
WHERE DATE(t.txn_date)<DATE(u.signup_date);
