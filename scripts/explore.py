import pandas as pd 
import numpy as np
df =pd.read_csv("data/raw/DataAnalyst.csv")
print(df)
print("\nInformations :")
print(df.info())
print(df.isnull().sum())
print(df["Salary Estimate"].head(10))
