import pandas as pandas
import os

cleaned_folder = "cleaned_Data"

for file in os.listdir(cleaned_folder):

    if file.endswith(".csv"):

        file_path = os.path.join(cleaned_folder, file)

        df = pandas.read_csv(file_path)

        print("\nFile Name:", file)
        print("Rows and Columns:", df.shape)

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:", df.duplicated().sum())

        print("\nData Types:")
        print(df.dtypes)

        print("--------------------------------")