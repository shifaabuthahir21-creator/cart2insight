import pandas as pandas
from sqlalchemy import create_engine

engine = create_engine("sqlite:///cart2insights.db")

df = pandas.read_sql("SELECT * FROM product_category_name_translation LIMIT 5",engine) 

print("column Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)