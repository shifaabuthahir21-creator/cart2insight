import pandas as pd
import matplotlib.pyplot as plt
import os

data_folder = "cleaned_Data"

orders = pd.read_csv(os.path.join(data_folder, "olist_orders_dataset.csv"))

items = pd.read_csv(os.path.join(data_folder, "olist_order_items_dataset.csv"))

print("Orders Dataset:")
print(orders.head())

print("\nOrder Items Dataset:")
print(items.head())

print("\nOrder Status Analysis:")
print(orders["order_status"].value_counts())

orders["order_status"].value_counts().plot(kind="bar")

plt.title("Order Status Count")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

reviews = pd.read_csv(  os.path.join(data_folder, "olist_order_reviews_dataset.csv"))

print("\nReview Dataset:")
print(reviews.head())

print("\nReview Score Count:")
print(reviews["review_score"].value_counts())

orders["order_purchase_timestamp"] = pd.to_datetime( orders["order_purchase_timestamp"])

orders["order_delivered_customer_date"] = pd.to_datetime( orders["order_delivered_customer_date"])

orders["delivery_days"] = (orders["order_delivered_customer_date"] - orders["order_purchase_timestamp"]).dt.days

print("\nDelivery Days Summary:")
print(orders["delivery_days"].describe())

merged_data = pd.merge(orders[["order_id", "delivery_days"]],reviews[["order_id", "review_score"]],on="order_id",how="inner")

print("\nDelivery Days and Review Score:")
print(merged_data.head())

print("\nDelivery and Review Data Summary:")
print(merged_data[["delivery_days", "review_score"]].describe())

merged_data = merged_data.dropna(
    subset=["delivery_days", "review_score"]
)

merged_data["delivery_group"] = pd.cut(merged_data["delivery_days"],bins=[-1, 5, 10, 15, float("inf")],labels=["0-5 days", "6-10 days", "11-15 days", "Above 15 days"])

average_review = merged_data.groupby("delivery_group")["review_score"].mean()

print("\nAverage Review Score by Delivery Days:")
print(average_review)

average_review.plot(kind="bar")
plt.title("Delivery Days vs Review Score")
plt.xlabel("Delivery Time")
plt.ylabel("Average Review Score")
plt.tight_layout()
plt.show()

items["total_value"] = items["price"] + items["freight_value"]

order_value = items.groupby("order_id")["total_value"].sum()

merged_data = merged_data.merge(
    order_value.rename("order_value"),
    on="order_id",
    how="left"
)

print("\nMultivariate Analysis Data:")
print(merged_data.head())

print("\nMultivariate Data Summary:")
print(merged_data[[
    "delivery_days",
    "review_score",
    "order_value"
]].describe())

correlation = merged_data[[
    "delivery_days",
    "review_score",
    "order_value"
]].corr()

print("\nCorrelation Matrix:")
print(correlation)

plt.figure(figsize=(7, 5))
plt.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)

plt.colorbar()
plt.xticks(range(3), correlation.columns, rotation=45)
plt.yticks(range(3), correlation.columns)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["purchase_month"] = (orders["order_purchase_timestamp"].dt.to_period("M"))

monthly_orders = orders.groupby("purchase_month")["order_id"].count()

print("\nMonthly Orders:")
print(monthly_orders)

monthly_orders.plot(kind="line", marker="o")
plt.title("Monthly Orders Trend")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

orders["purchase_month"] = orders["order_purchase_timestamp"].dt.to_period("M")

monthly_revenue_data = items.merge(orders[["order_id", "purchase_month"]],on="order_id",how="inner")

monthly_revenue = monthly_revenue_data.groupby("purchase_month")["total_value"].sum()

print("\nMonthly Revenue:")
print(monthly_revenue)

monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

payments = pd.read_csv(os.path.join(data_folder, "olist_order_payments_dataset.csv"))

print("\nPayment Method Count:")
print(payments["payment_type"].value_counts())

payments["payment_type"].value_counts().plot(kind="bar")
plt.title("Payment Method Analysis")
plt.xlabel("Payment Type")
plt.ylabel("Number of Payments")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

products = pd.read_csv(
    os.path.join(data_folder, "olist_products_dataset.csv")
)

category_translation = pd.read_csv(
    os.path.join(data_folder, "product_category_name_translation.csv")
)

products = products.merge(
    category_translation,
    on="product_category_name",
    how="left"
)

category_data = items.merge(
    products[["product_id", "product_category_name_english"]],
    on="product_id",
    how="left"
)

category_revenue = category_data.groupby("product_category_name_english")["total_value"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Product Categories by Revenue:")
print(category_revenue)

category_revenue.plot(kind="bar")
plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Product Category")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

sellers = pd.read_csv(
    os.path.join(data_folder, "olist_sellers_dataset.csv")
)

seller_data = items.merge(
    sellers[["seller_id"]],
    on="seller_id",
    how="inner"
)

seller_revenue = seller_data.groupby("seller_id")["price"].sum()

top_sellers = seller_revenue.sort_values(ascending=False).head(10)

print("\nTop 10 Sellers by Revenue:")
print(top_sellers)

top_sellers.sort_values().plot(kind="barh")
plt.title("Top 10 Sellers by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Seller ID")
plt.tight_layout()
plt.show()

seller_orders = items.groupby("seller_id")["order_id"].nunique()

top_sellers_orders = seller_orders.sort_values(ascending=False).head(10)

print("\nTop 10 Sellers by Order Count:")
print(top_sellers_orders)

top_sellers_orders.sort_values().plot(kind="barh")
plt.title("Top 10 Sellers by Order Count")
plt.xlabel("Number of Orders")
plt.ylabel("Seller ID")
plt.tight_layout()
plt.show()

print("\nReview Score Distribution:")
print(reviews["review_score"].value_counts().sort_index())

reviews["review_score"].value_counts().sort_index().plot(kind="bar")

plt.title("Review Score Distribution")
plt.xlabel("Review Score")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

orders["order_estimated_delivery_date"] = pd.to_datetime(
    orders["order_estimated_delivery_date"],
    errors="coerce"
)

orders["delivery_delay_days"] = (
    orders["order_delivered_customer_date"] -
    orders["order_estimated_delivery_date"]
).dt.days

orders["delivery_status"] = orders["delivery_delay_days"].apply(lambda x: "Delayed" if x > 0 else "On Time / Early"if pd.notna(x) else "Not Delivered")

print("\nDelivery Status Count:")
print(orders["delivery_status"].value_counts())

orders["delivery_status"].value_counts().plot(kind="bar")

plt.title("Delivery Delay Analysis")
plt.xlabel("Delivery Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

review_category_data = reviews.merge(items[["order_id", "product_id"]],on="order_id",how="inner")

review_category_data = review_category_data.merge(products[["product_id", "product_category_name_english"]],on="product_id",how="left")

category_reviews = review_category_data.groupby("product_category_name_english").agg(review_count=("review_score", "count"),average_score=("review_score", "mean"))

top_categories = category_reviews.sort_values(by="review_count",ascending=False).head(10)

print("\nTop 10 Categories by Review Count:")
print(top_categories)

top_categories["review_count"].plot(kind="bar")

plt.title("Top 10 Product Categories by Reviews")
plt.xlabel("Product Category")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

average_category_score = category_reviews.sort_values(
    by="average_score",
    ascending=False
).head(10)

print("\nTop 10 Categories by Average Review Score:")
print(average_category_score)

average_category_score["average_score"].plot(kind="bar")

plt.title("Average Review Score by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Review Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

from scipy.stats import f_oneway

category_data = items.merge(products[["product_id", "product_category_name_english"]],on="product_id",how="left")

category_order_value = category_data.groupby(["order_id", "product_category_name_english"])["total_value"].sum().reset_index(name="order_value")

category_order_value = category_order_value.dropna(subset=["product_category_name_english", "order_value"])

groups = [group["order_value"].values for _, group in category_order_value.groupby("product_category_name_english")if len(group) >= 2]

f_stat, p_value = f_oneway(*groups)

print("\nOne-Way ANOVA Test")
print("Number of Categories:", len(groups))
print("F-Statistic:", f_stat)
print("P-Value:", p_value)

if p_value < 0.05:
    print("Result: Significant difference found between product categories.")
else:
    print("Result: No significant difference found between product categories.")

from scipy.stats import chi2_contingency

payment_data = payments.merge(orders[["order_id", "order_status"]],on="order_id",how="inner")

contingency_table = pd.crosstab(payment_data["payment_type"],payment_data["order_status"])

chi2, p_value, dof, expected = chi2_contingency(contingency_table)

print("\nChi-Square Test")
print("Chi-Square Statistic:", chi2)
print("P-Value:", p_value)
print("Degrees of Freedom:", dof)

if p_value < 0.05:
    print("Result: Significant association found between payment method and order status.")
else:
    print("Result: No significant association found between payment method and order status.")