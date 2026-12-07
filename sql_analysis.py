import sqlite3
import pandas as pd

conn = sqlite3.connect("cart2insights.db")

print("Database connected successfully!")

cursor = conn.cursor()

cursor.execute("""SELECT name FROM sqlite_master WHERE type = 'table';""")

tables = cursor.fetchall()

print("\nAvailable Tables:")
for table in tables:
    print(table[0])


cursor.execute("""SELECT COUNT(*) FROM olist_orders_dataset;""")

total_orders = cursor.fetchone()

print("\nTotal Number of Orders:", total_orders[0])

cursor.execute("""SELECT COUNT(DISTINCT customer_unique_id) FROM olist_customers_dataset;""")

total_customers = cursor.fetchone()

print("\nTotal Number of Customers:", total_customers[0])

cursor.execute("""SELECT order_status, COUNT(*) FROM olist_orders_dataset GROUP BY order_status ORDER BY COUNT(*) DESC;""")

status_results = cursor.fetchall()

print("\nOrder Status Analysis:")
for status, count in status_results:
    print(status, ":", count)

cursor.execute("""SELECT SUM(price) FROM olist_order_items_dataset;""")

total_revenue = cursor.fetchone()

print("\nTotal Revenue:", total_revenue[0])

cursor.execute("""
SELECT AVG(order_total)
FROM (SELECT order_id, SUM(price) AS order_total FROM olist_order_items_dataset GROUP BY order_id);""")

average_order_value = cursor.fetchone()

print("\nAverage Order Value:", average_order_value[0])

cursor.execute("""
SELECT payment_type, COUNT(*) FROM olist_order_payments_dataset GROUP BY payment_type ORDER BY COUNT(*) DESC;""")

payment_results = cursor.fetchall()

print("\nPayment Method Analysis:")
for payment, count in payment_results:
    print(payment, ":", count)

cursor.execute("""SELECT payment_type, SUM(payment_value) FROM olist_order_payments_dataset GROUP BY payment_type ORDER BY SUM(payment_value) DESC;""")

revenue_results = cursor.fetchall()

print("\nRevenue by Payment Method:")
for payment, revenue in revenue_results:
    print(payment, ":", round(revenue, 2))

cursor.execute("""SELECT p.product_category_name,SUM(oi.price) AS total_revenue FROM olist_order_items_dataset oi JOIN olist_products_dataset p ON oi.product_id = p.product_id GROUP BY p.product_category_name ORDER BY total_revenue DESC LIMIT 10;""")

category_revenue = cursor.fetchall()

print("\nTop 10 Product Categories by Revenue:")
for category, revenue in category_revenue:
    print(category, ":", round(revenue, 2))

cursor.execute("""SELECT c.customer_unique_id,COUNT(o.order_id) AS total_orders FROM olist_customers_dataset c JOIN olist_orders_dataset o ON c.customer_id = o.customer_id GROUP BY c.customer_unique_id ORDER BY total_orders DESC LIMIT 10;""")

customer_results = cursor.fetchall()

print("\nTop 10 Customers by Order Count:")
for customer, count in customer_results:
    print(customer, ":", count)

cursor.execute("""
SELECT s.seller_id,
       COUNT(DISTINCT oi.order_id) AS total_orders,
       ROUND(SUM(oi.price), 2) AS total_revenue
FROM olist_sellers_dataset s
JOIN olist_order_items_dataset oi
ON s.seller_id = oi.seller_id
GROUP BY s.seller_id
ORDER BY total_revenue DESC
LIMIT 10;
""")

seller_results = cursor.fetchall()

print("\nTop 10 Sellers by Revenue:")
for seller, orders, revenue in seller_results:
    print(seller, ":", orders, "orders | Revenue:", revenue)

cursor.execute("""
SELECT order_id, order_value
FROM (
    SELECT order_id, SUM(price) AS order_value
    FROM olist_order_items_dataset
    GROUP BY order_id
)
WHERE order_value > (
    SELECT AVG(order_total)
    FROM (
        SELECT SUM(price) AS order_total
        FROM olist_order_items_dataset
        GROUP BY order_id
    )
)
ORDER BY order_value DESC
LIMIT 10;
""")

results = cursor.fetchall()

print("\nTop 10 Orders Above Average Value:")
for order_id, value in results:
    print(order_id, ":", round(value, 2))

cursor.execute("""
WITH customer_spending AS (
    SELECT c.customer_unique_id,
           SUM(oi.price) AS total_spending
    FROM olist_customers_dataset c
    JOIN olist_orders_dataset o
        ON c.customer_id = o.customer_id
    JOIN olist_order_items_dataset oi
        ON o.order_id = oi.order_id
    GROUP BY c.customer_unique_id
)
SELECT customer_unique_id, total_spending
FROM customer_spending
ORDER BY total_spending DESC
LIMIT 10;
""")

cte_results = cursor.fetchall()

print("\nTop 10 Customers by Spending:")
for customer, spending in cte_results:
    print(customer, ":", round(spending, 2))    

cursor.execute("""
WITH customer_spending AS (
    SELECT c.customer_unique_id,
           SUM(oi.price) AS total_spending
    FROM olist_customers_dataset c
    JOIN olist_orders_dataset o
        ON c.customer_id = o.customer_id
    JOIN olist_order_items_dataset oi
        ON o.order_id = oi.order_id
    GROUP BY c.customer_unique_id
)
SELECT customer_unique_id,
       total_spending,
       DENSE_RANK() OVER (
           ORDER BY total_spending DESC
       ) AS customer_rank
FROM customer_spending
ORDER BY customer_rank
LIMIT 10;
""")

rank_results = cursor.fetchall()

print("\nTop 10 Customers by Spending Rank:")
for customer, spending, rank in rank_results:
    print("Rank:", rank, "| Spending:", round(spending, 2))