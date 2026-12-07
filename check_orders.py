import pandas as pd

df = pd.read_csv("cleaned_Data/olist_orders_dataset.csv")

# Load Order Items Data
items = pd.read_csv("cleaned_Data/olist_order_items_dataset.csv")


print("\nOrder Status Count:")
print(df["order_status"].value_counts())


print("\nMissing Delivery Dates by Order Status:")
print(df.groupby("order_status")["order_delivered_customer_date"].apply(
    lambda x: x.isnull().sum()
))


date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

print("\nDate Column Data Types:")
print(df[date_columns].dtypes)


df["delivery_days"] = (
    df["order_delivered_customer_date"] -
    df["order_purchase_timestamp"]
).dt.days

print("\nDelivery Days Summary:")
print(df["delivery_days"].describe())


df["delivery_delay_days"] = (
    df["order_delivered_customer_date"] -
    df["order_estimated_delivery_date"]
).dt.days

print("\nDelivery Delay Summary:")
print(df["delivery_delay_days"].describe())



delayed_orders = (df["delivery_delay_days"] > 0).sum()

on_time_orders = (df["delivery_delay_days"] <= 0).sum()

total_orders = delayed_orders + on_time_orders

print("\nDelayed Orders:", delayed_orders)
print("On-time or Early Orders:", on_time_orders)

if total_orders > 0:
    print("Delayed Percentage:", round(delayed_orders / total_orders * 100, 2), "%")
    print("On-time Percentage:", round(on_time_orders / total_orders * 100, 2), "%")



items["total_value"] = items["price"] + items["freight_value"]

order_value = items.groupby("order_id")["total_value"].sum()

print("\nTotal Order Value Summary:")
print(order_value.describe())


print("\nTop 10 Orders by Value:")
print(order_value.sort_values(ascending=False).head(10))