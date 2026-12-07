import pandas as pandas
import os

data_folder = "cart2Insights Dataset"

for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        df = pandas.read_csv(os.path.join(data_folder,file))
        print("\nFile:",file)
        print("Rows and Columns:",df.shape)
        print("Total Missing Values:",df.isnull().sum().sum())
        print(df.isnull().sum())

      