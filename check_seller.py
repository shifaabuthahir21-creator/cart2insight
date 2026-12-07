import pandas as pandas

sellers = pandas.read_csv("cleaned_Data/olist_sellers_dataset.csv")

items = pandas.read_csv("cleaned_Data/olist_order_items_dataset.csv")

print("Seller Data:")
print(sellers.head())

print("\nOrder Items Data:")
print(items.head())

seller_orders = items.groupby("seller_id")["order_id"].nunique()

print("\nSeller Order Count Summary:")
print(seller_orders.describe())

print("\nTop 10 Sellers by Order Count:")
print(seller_orders.sort_values(ascending=False).head(10))

seller_revenue = items.groupby("seller_id")["price"].sum()

print("\nSeller Revenue Summary:")
print(seller_revenue.describe())

print("\nTop 10 Sellers by Revenue:")
print(seller_revenue.sort_values(ascending=False).head(10))