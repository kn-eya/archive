import duckdb
import pandas as pd

con = duckdb.connect("jobs_warehouse.db")

fact = pd.read_csv("fact_job_postings.csv")
company = pd.read_csv("dim_company.csv")
location = pd.read_csv("dim_location.csv")
job = pd.read_csv("dim_job.csv")
industry = pd.read_csv("dim_industry.csv")

con.execute("CREATE OR REPLACE TABLE fact_job_postings AS SELECT * FROM fact")
con.execute("CREATE OR REPLACE TABLE dim_company AS SELECT * FROM company")
con.execute("CREATE OR REPLACE TABLE dim_location AS SELECT * FROM location")
con.execute("CREATE OR REPLACE TABLE dim_job AS SELECT * FROM job")
con.execute("CREATE OR REPLACE TABLE dim_industry AS SELECT * FROM industry")

print("Tables reloaded successfully")