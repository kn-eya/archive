import pandas as pd

# Charger les données nettoyées
df = pd.read_csv("cleaned_jobs.csv")

# =========================
# DIM_COMPANY
# =========================
dim_company = df[[
    "Company Name",
    "Headquarters",
    "Size",
    "Founded",
    "Type of ownership",
    "Revenue",
    "Rating"
]].drop_duplicates().reset_index(drop=True)

dim_company["company_id"] = dim_company.index + 1

# =========================
# DIM_LOCATION
# =========================
dim_location = df[["Location"]].drop_duplicates().reset_index(drop=True)

dim_location["location_id"] = dim_location.index + 1

# =========================
# DIM_JOB
# =========================
dim_job = df[["Job Title"]].drop_duplicates().reset_index(drop=True)

dim_job["job_id"] = dim_job.index + 1

# =========================
# DIM_INDUSTRY
# =========================
dim_industry = df[["Industry", "Sector"]].drop_duplicates().reset_index(drop=True)

dim_industry["industry_id"] = dim_industry.index + 1

# =========================
# FACT_JOB_POSTINGS
# =========================

fact_job_postings = df.merge(
    dim_company,
    on=[
        "Company Name",
        "Headquarters",
        "Size",
        "Founded",
        "Type of ownership",
        "Revenue",
        "Rating"
    ]
)

fact_job_postings = fact_job_postings.merge(
    dim_location,
    on="Location"
)

fact_job_postings = fact_job_postings.merge(
    dim_job,
    on="Job Title"
)

fact_job_postings = fact_job_postings.merge(
    dim_industry,
    on=["Industry", "Sector"]
)

# Garder uniquement les colonnes de la FACT
fact_job_postings = fact_job_postings[[
    "job_id",
    "company_id",
    "location_id",
    "industry_id",
    "min_salary",
    "max_salary",
    "avg_salary"
]]

# =========================
# Vérification
# =========================

print("\nFACT_JOB_POSTINGS")
print(fact_job_postings.head())

print("\nDIM_COMPANY")
print(dim_company.head())

print("\nDIM_LOCATION")
print(dim_location.head())

print("\nDIM_JOB")
print(dim_job.head())

print("\nDIM_INDUSTRY")
print(dim_industry.head())

# =========================
# Export CSV
# =========================

fact_job_postings.to_csv("fact_job_postings.csv", index=False)
dim_company.to_csv("dim_company.csv", index=False)
dim_location.to_csv("dim_location.csv", index=False)
dim_job.to_csv("dim_job.csv", index=False)
dim_industry.to_csv("dim_industry.csv", index=False)

print("\nWarehouse files generated successfully!")