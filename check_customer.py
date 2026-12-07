import pandas as pandas

orders = pandas.read_csv("cleaned_Data/olist_orders_dataset.csv")
customers = pandas.read_csv("cleaned_Data/olist_customers_dataset.csv")

df = pandas.merge(orders, customers, on="customer_id")

customer_orders = df.groupby("customer_unique_id")["order_id"].count()

print("\nCustomer Order Count:")
print(customer_orders.describe())

print("\nTop 10 Customers:")
print(customer_orders.sort_values(ascending=False).head(10))

repeat_customers = customer_orders[customer_orders > 1]

print("\nTotal Repeat Customers:")
print(len(repeat_customers))

print("\nTotal One-Time Customers:")
print((customer_orders == 1).sum())

print("\nRepeat Customer Order Details:")
print(repeat_customers.sort_values(ascending=False).head(10))

payments = pandas.read_csv(
    "cleaned_Data/olist_order_payments_dataset.csv"
)

order_payments = payments.groupby("order_id")["payment_value"].sum()

df = df.merge(order_payments, on="order_id", how="left")

customer_spending = df.groupby("customer_unique_id")["payment_value"].sum()

print("\nCustomer Spending Summary:")
print(customer_spending.describe())

print("\nTop 10 Customers by Spending:")
print(customer_spending.sort_values(ascending=False).head(10))

customer_order_value = df.groupby("customer_unique_id")["payment_value"].mean()

print("\nAverage Order Value:")
print(customer_order_value.describe())

print("\nTop 10 Customers by AOV:")
print(customer_order_value.sort_values(ascending=False).head(10))