import pandas as pandas
from sqlalchemy import create_engine
import os

data_folder = "cleaned_Data"

engine = create_engine("sqlite:///cart2insights.db")

for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        table_name = file.replace(".csv","")
        file_path = os.path.join(data_folder,file)
        df = pandas.read_csv(file_path)
        df.to_sql(table_name,engine,if_exists = "replace",index = False)
        print(table_name, "uploaded successfully")