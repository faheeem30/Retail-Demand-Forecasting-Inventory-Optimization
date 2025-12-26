import pandas as pd

df = pd.read_csv("retail_sales.csv", parse_dates=["date"])

print(df.head())
print(df.info())

df = df.drop_duplicates()

df["units_sold"] = df["units_sold"].fillna(0)
df["promotion_flag"] = df["promotion_flag"].fillna(0)
df["inventory_level"] = df["inventory_level"].fillna(
    df["inventory_level"].median()
)

df["revenue"] = df["units_sold"] * df["unit_price"]

df["month"] = df["date"].dt.month
df["day_of_week"] = df["date"].dt.day_name()

df.to_csv("cleaned_retail_sales.csv", index=False)

print("Data cleaning completed successfully")
