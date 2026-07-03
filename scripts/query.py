import duckdb

con = duckdb.connect("jobs_warehouse.db")

# KPI 1
print(con.execute("""
SELECT AVG(avg_salary) AS global_avg
FROM fact_job_postings;
""").fetchdf())

# KPI 2
print(con.execute("""
SELECT i.Industry, AVG(f.avg_salary)
FROM fact_job_postings f
JOIN dim_industry i
    ON f.industry_id = i.industry_id
GROUP BY i.Industry;
""").fetchdf())