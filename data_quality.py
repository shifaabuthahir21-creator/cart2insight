import pandas as pandas
import os

data_folder = "Cleaned_Data"

for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(data_folder,file)
        df = pandas.read_csv(file_path)

        print("\nDataset:",file)
        print("Missing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows Check:")

        for file in os.listdir(data_folder):
            if file.endswith(".csv"):
                file_path = os.path.join(data_folder,file)
                df = pandas.read_csv(file_path)

                print(file,";",df.duplicated().sum())

                print("\nPrimary Key Check:")

primary_keys = {
    "olist_customers_dataset.csv": "customer_id",
    "olist_orders_dataset.csv": "order_id",
    "olist_order_items_dataset.csv": "order_id",
    "olist_order_payments_dataset.csv": "order_id",
    "olist_order_reviews_dataset.csv": "review_id",
    "olist_products_dataset.csv": "product_id",
    "olist_sellers_dataset.csv": "seller_id"
}

for file, key in primary_keys.items():
    df = pandas.read_csv(os.path.join(data_folder,file))
    print(file, ":", df[key].is_unique)
                
df = pandas.read_csv(os.path.join(data_folder,"olist_order_items_dataset.csv"))            
print("Order Items Composite Key:",df[["order_id","order_item_id"]].duplicated().sum()==0)

df = pandas.read_csv(os.path.join(data_folder,"olist_order_payments_dataset.csv"))            
print("Payments Composite Key:",df[["order_id","payment_sequential"]].duplicated().sum()==0)

df = pandas.read_csv(os.path.join(data_folder,"olist_order_reviews_dataset.csv"))            
print("Review ID Duplicates:",df[["review_id"]].duplicated().sum())           
print(df[df["review_id"].duplicated(keep = False)][["review_id","order_id"]].head(10))

print("Unique Review IDs:",df["review_id"].nunique())

duplicate_reviews = df.groupby("review_id")["order_id"].nunique()

print("Review IDs linked to multiple Orders:",
      (duplicate_reviews > 1).sum())

print("Duplicate Review ID + Order ID:",
df.duplicated(subset=["review_id", "order_id"]).sum())

customers = pandas.read_csv(os.path.join(data_folder, "olist_customers_dataset.csv"))
orders = pandas.read_csv(os.path.join(data_folder, "olist_orders_dataset.csv"))

print("Orders with missing Customer ID:",
      (~orders["customer_id"].isin(customers["customer_id"])).sum())

products = pandas.read_csv(os.path.join(data_folder, "olist_products_dataset.csv"))
items = pandas.read_csv(os.path.join(data_folder, "olist_order_items_dataset.csv"))

print("Order Items with missing Product ID:",
      (~items["product_id"].isin(products["product_id"])).sum())     

sellers = pandas.read_csv(os.path.join(data_folder, "olist_sellers_dataset.csv"))
items = pandas.read_csv(os.path.join(data_folder, "olist_order_items_dataset.csv"))

print("Order Items with missing Seller ID:",
      (~items["seller_id"].isin(sellers["seller_id"])).sum())       