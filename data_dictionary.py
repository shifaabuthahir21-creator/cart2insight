import pandas as pandas
import os

data_folder = "Cleaned_Data"

dictionary = []

for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(data_folder,file)
        df = pandas.read_csv(file_path)

        for column in df.columns:
            dictionary.append({"Table Name":file.replace(".csv",""),"column Name":column,"Data Type":str(df[column].dtype),"Description":"" })

        data_dictionary = pandas.DataFrame(dictionary)

        data_dictionary.to_csv("data_dictionary.csv",index = False)

        print("Data Dictionary created successfully!")
        print(data_dictionary)