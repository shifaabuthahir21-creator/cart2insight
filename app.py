import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(page_title="Cart2Insights Dashboard", layout="wide")

st.title("🛒 Cart2Insights")
st.subheader("Decoding E-Commerce Performance")

st.write("Welcome to our E-Commerce Analytics Dashboard!")

conn = sqlite3.connect("cart2insights.db")

st.success("Database Connected Successfully!")

orders = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM olist_orders_dataset", conn
)

customers = pd.read_sql_query(
    "SELECT COUNT(DISTINCT customer_unique_id) AS total FROM olist_customers_dataset", conn
)

revenue = pd.read_sql_query(
    "SELECT SUM(price) AS total FROM olist_order_items_dataset", conn
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Orders", f"{orders.iloc[0, 0]:,}")
col2.metric("Total Customers", f"{customers.iloc[0, 0]:,}")
col3.metric("Total Revenue", f"₹{revenue.iloc[0, 0]:,.2f}")


st.subheader("Order Status Analysis")

order_status = pd.read_sql_query("""
SELECT order_status, COUNT(*) AS total_orders
FROM olist_orders_dataset
GROUP BY order_status
ORDER BY total_orders DESC
""", conn)

st.bar_chart(
    order_status.set_index("order_status")["total_orders"]
)

st.subheader("Monthly Orders Trend")

monthly_orders = pd.read_sql_query("""
SELECT strftime('%Y-%m', order_purchase_timestamp) AS month,
       COUNT(*) AS total_orders
FROM olist_orders_dataset
WHERE order_purchase_timestamp IS NOT NULL
GROUP BY month
ORDER BY month
""", conn)

st.line_chart(
    monthly_orders.set_index("month")["total_orders"]
)

st.subheader("Monthly Revenue Trend")

monthly_revenue = pd.read_sql_query("""
SELECT strftime('%Y-%m', o.order_purchase_timestamp) AS month,
       SUM(oi.price) AS total_revenue
FROM olist_orders_dataset o
JOIN olist_order_items_dataset oi
ON o.order_id = oi.order_id
WHERE o.order_purchase_timestamp IS NOT NULL
GROUP BY month
ORDER BY month
""", conn)

st.line_chart(
    monthly_revenue.set_index("month")["total_revenue"]
)

st.subheader("Payment Method Analysis")

payment_data = pd.read_sql_query("""
SELECT payment_type,
       COUNT(*) AS total_payments
FROM olist_order_payments_dataset
GROUP BY payment_type
ORDER BY total_payments DESC
""", conn)

st.bar_chart(
    payment_data.set_index("payment_type")["total_payments"]
)

st.subheader("Top 10 Product Categories by Revenue")

category_revenue = pd.read_sql_query("""
SELECT p.product_category_name,
       SUM(oi.price) AS total_revenue
FROM olist_order_items_dataset oi
JOIN olist_products_dataset p
ON oi.product_id = p.product_id
WHERE p.product_category_name IS NOT NULL
GROUP BY p.product_category_name
ORDER BY total_revenue DESC
LIMIT 10
""", conn)

st.bar_chart(
    category_revenue.set_index("product_category_name")["total_revenue"]
)

st.subheader("Top 10 Sellers by Revenue")

seller_revenue = pd.read_sql_query("""
SELECT seller_id,
       ROUND(SUM(price), 2) AS total_revenue
FROM olist_order_items_dataset
GROUP BY seller_id
ORDER BY total_revenue DESC
LIMIT 10
""", conn)

st.bar_chart(
    seller_revenue.set_index("seller_id")["total_revenue"]
)
st.subheader("Average Delivery Time")

delivery_data = pd.read_sql_query("""
SELECT AVG(
    julianday(order_delivered_customer_date) -
    julianday(order_purchase_timestamp)
) AS avg_delivery_days
FROM olist_orders_dataset
WHERE order_delivered_customer_date IS NOT NULL
""", conn)

avg_days = delivery_data.iloc[0, 0]

st.metric("Average Delivery Days", f"{avg_days:.2f} Days")

st.subheader("Delivery Delay Analysis")

delay_data = pd.read_sql_query("""
SELECT
    CASE
        WHEN julianday(order_delivered_customer_date) >
             julianday(order_estimated_delivery_date)
        THEN 'Delayed'
        ELSE 'On Time'
    END AS delivery_status,
    COUNT(*) AS total_orders
FROM olist_orders_dataset
WHERE order_delivered_customer_date IS NOT NULL
GROUP BY delivery_status
""", conn)

st.bar_chart(
    delay_data.set_index("delivery_status")["total_orders"]
)

st.subheader("Customer Review Analysis")

review_data = pd.read_sql_query("""
SELECT review_score,
       COUNT(*) AS total_reviews
FROM olist_order_reviews_dataset
GROUP BY review_score
ORDER BY review_score
""", conn)

st.bar_chart(
    review_data.set_index("review_score")["total_reviews"]
)

st.subheader("Repeat vs One-Time Customers")

customer_data = pd.read_sql_query("""
SELECT
    CASE
        WHEN order_count > 1 THEN 'Repeat Customer'
        ELSE 'One-Time Customer'
    END AS customer_type,
    COUNT(*) AS total_customers
FROM (
    SELECT c.customer_unique_id,
           COUNT(o.order_id) AS order_count
    FROM olist_customers_dataset c
    JOIN olist_orders_dataset o
    ON c.customer_id = o.customer_id
    GROUP BY c.customer_unique_id
)
GROUP BY customer_type
""", conn)

st.bar_chart(
    customer_data.set_index("customer_type")["total_customers"]
)

st.subheader("Average Review Score by Product Category")

category_reviews = pd.read_sql_query("""
SELECT p.product_category_name,
       ROUND(AVG(r.review_score), 2) AS avg_review_score
FROM olist_order_reviews_dataset r
JOIN olist_order_items_dataset oi
    ON r.order_id = oi.order_id
JOIN olist_products_dataset p
    ON oi.product_id = p.product_id
WHERE p.product_category_name IS NOT NULL
GROUP BY p.product_category_name
ORDER BY avg_review_score DESC
LIMIT 10
""", conn)

st.bar_chart(
    category_reviews.set_index("product_category_name")["avg_review_score"]
)