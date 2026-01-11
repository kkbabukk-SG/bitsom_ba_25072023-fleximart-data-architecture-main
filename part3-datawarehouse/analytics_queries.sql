-- Query 1: Monthly Sales Drill-Down
SELECT 
    d.year,
    d.quarter,
    d.month_name,
    COUNT(DISTINCT f.sale_key) AS total_orders,
    SUM(f.total_amount) AS total_sales,
    SUM(f.quantity_sold) AS total_quantity
FROM fact_sales f
JOIN dim_date d ON f.date_key = d.date_key
WHERE d.year = 2024
GROUP BY d.year, d.quarter, d.month_name
ORDER BY d.year, d.quarter, MONTH(d.full_date);

-- Query 2: Top 10 Products by Revenue
WITH product_revenue AS (
    SELECT 
        p.product_name,
        p.category,
        SUM(f.quantity_sold) AS units_sold,
        SUM(f.total_amount) AS revenue
    FROM fact_sales f
    JOIN dim_product p ON f.product_key = p.product_key
    GROUP BY p.product_key, p.product_name, p.category
)
SELECT 
    product_name,
    category,
    units_sold,
    revenue,
    ROUND((revenue / SUM(revenue) OVER()) * 100, 2) AS revenue_percentage
FROM product_revenue
ORDER BY revenue DESC
LIMIT 10;

-- Query 3: Customer Segmentation
WITH customer_spending AS (
    SELECT 
        c.customer_key,
        c.customer_name,
        SUM(f.total_amount) AS total_spent
    FROM fact_sales f
    JOIN dim_customer c ON f.customer_key = c.customer_key
    GROUP BY c.customer_key, c.customer_name
)
SELECT 
    CASE 
        WHEN total_spent > 50000 THEN 'High Value'
        WHEN total_spent >= 20000 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS customer_segment,
    COUNT(*) AS customer_count,
    SUM(total_spent) AS total_revenue,
    ROUND(AVG(total_spent), 2) AS avg_revenue
FROM customer_spending
GROUP BY 
    CASE 
        WHEN total_spent > 50000 THEN 'High Value'
        WHEN total_spent >= 20000 THEN 'Medium Value'
        ELSE 'Low Value'
    END
ORDER BY total_revenue DESC;