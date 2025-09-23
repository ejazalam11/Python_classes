import pandas as pd
import numpy as np

df = pd.read_csv("Movies_Dataset.csv")
# print(df.head())   
# print(df.shape)   
# print(df.shape)
# print(df.info())     
# print(df.describe()) 
# print(df.isnull().sum())
# df["Certificate"] = df["Certificate"].fillna(50)
# print (df.isnull().sum())

df = pd.read_csv("Movies_Dataset.csv")

# Select numeric column
col = "IMDB_Rating"

Q1 = df[col].quantile(0.25)
Q3 = df[col].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]

print(f"Lower bound: {lower_bound}")
print(f"Upper bound: {upper_bound}")
print("Outliers in IMDB_Rating:")
print(outliers[[col]])