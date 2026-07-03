import pandas as pd 
import numpy as np
df =pd.read_csv("DataAnalyst.csv")
df["Salary Estimate"] = df["Salary Estimate"].str.replace("K", "")
df["Salary Estimate"] = df["Salary Estimate"].str.replace("$", "")
df["Salary Estimate"] = df["Salary Estimate"].str.replace("(", "")
df["Salary Estimate"] = df["Salary Estimate"].str.replace(")", "")
df["Salary Estimate"] = df["Salary Estimate"].str.replace("Glassdoor est.", "")
print(df["Salary Estimate"].head(10))
df["salary_range"] = df["Salary Estimate"].str.split("-")
print(df["salary_range"])
df["min_salary"] = df["salary_range"].str[0]
df["max_salary"] = df["salary_range"].str[1]
print(df["Salary Estimate"].head(10))
print(df["min_salary"],df["max_salary"])
df["min_salary"] = pd.to_numeric(df["min_salary"])
df["max_salary"] = pd.to_numeric(df["max_salary"])
df["avg_salary"] = (df["min_salary"] + df["max_salary"]) / 2
df.drop(columns=["salary_range"], inplace=True)
print(df.columns.tolist())
df.to_csv("cleaned_jobs.csv", index=False)

print("Cleaned file saved successfully")

