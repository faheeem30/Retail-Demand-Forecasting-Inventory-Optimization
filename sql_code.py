import sqlite3
import pandas as pd

df = pd.read_csv("cleaned_retail_sales.csv")

conn = sqlite3.connect("retail.db")

df.to_sql("retail_sales", conn, if_exists="replace", index=False)

query = """
SELECT
    store_id,
    product_id,
    SUM(units_sold) AS total_units_sold,
    SUM(revenue) AS total_revenue
FROM retail_sales
GROUP BY store_id, product_id
ORDER BY total_revenue DESC
"""
kpi_df = pd.read_sql_query(query, conn)

kpi_df.to_csv("store_product_performance.csv", index=False)

print("SQL aggregation completed successfully")
print(kpi_df.head())

conn.close()
