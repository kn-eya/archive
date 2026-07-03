import duckdb

con = duckdb.connect("jobs_warehouse.db")

result = con.execute("""
SELECT
    c."Company Name",
    AVG(f.avg_salary) AS average_salary,
    COUNT(*) AS number_of_jobs
FROM fact_job_postings f
JOIN dim_company c
    ON f.company_id = c.company_id
GROUP BY c."Company Name"
ORDER BY average_salary DESC
LIMIT 10
""").fetchdf()

print(result)