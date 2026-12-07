import pandas as pandas
import os

data_folder = "cart2Insights Dataset"

cleaned_folder = "cleaned_Data"

os.makedirs(cleaned_folder, exist_ok = True)

for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(data_folder,file)
        df = pandas.read_csv(file_path)
        print(df.columns.tolist())

        if file == "olist_order_reviews_dataset.csv":

           df["review_comment_title"] = df["review_comment_title"].fillna("No comment")

           df["review_comment_message"] = df["review_comment_message"].fillna("No comment")

           print(df.isnull().sum())


        df.to_csv(os.path.join(cleaned_folder,file), index = False)
        print("Cleaned file saved:",file)    