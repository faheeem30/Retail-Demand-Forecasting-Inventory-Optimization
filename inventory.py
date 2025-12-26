import pandas as pd

df = pd.read_csv("cleaned_retail_sales.csv")

monthly_demand = (
    df.groupby(["store_id", "product_id", "month"])["units_sold"]
      .sum()
      .reset_index()
)

forecast = (
    monthly_demand.groupby(["store_id", "product_id"])["units_sold"]
    .mean()
    .reset_index()
)

forecast.rename(
    columns={"units_sold": "avg_monthly_units"},
    inplace=True
)

forecast["forecasted_units"] = forecast["avg_monthly_units"].round()
forecast["recommended_inventory"] = (
    forecast["forecasted_units"] * 1.2
).round()

forecast.to_csv("demand_forecast.csv", index=False)

print(" Demand forecasting & inventory recommendation completed")
print(forecast.head())
