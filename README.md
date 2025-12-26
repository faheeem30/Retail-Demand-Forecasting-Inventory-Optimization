# Retail Demand Forecasting & Inventory Optimization

## Project Overview
This project demonstrates an end-to-end data analytics pipeline to convert raw retail sales data into demand forecasts and inventory recommendations.  
It simulates how analytics consulting companies like Ganit solve real-world retail problems using Python and SQL.

---

## Project Objective
- Analyze historical retail sales data
- Clean and prepare data for analysis
- Generate business KPIs using SQL
- Forecast product demand
- Recommend optimal inventory levels to avoid stock-outs and over-stocking

---

## File Structure & Purpose

### 1. retail_sales.csv
- Raw retail sales data (input file)
- Represents data received from a business/client

### 2. cleaning.py
- Loads raw data from `retail_sales.csv`
- Performs data cleaning (null handling, duplicates)
- Adds business features like revenue, month, day of week
- Outputs cleaned data

### 3. cleaned_retail_sales.csv
- Cleaned and analytics-ready dataset
- Used for SQL analysis and forecasting

### 4. sql_code.py
- Loads cleaned data into SQLite
- Runs SQL queries to calculate KPIs
- Aggregates sales and revenue by store and product

### 5. retail.db
- SQLite database created for SQL analysis
- Stores cleaned retail data in table format

### 6. store_product_performance.csv
- SQL output file
- Contains store-wise and product-wise performance metrics
- Helps identify top and low performing products

### 7. inventory.py
- Performs demand forecasting using historical averages
- Adds inventory recommendations with safety buffer
- Final decision-making logic

### 8. demand_forecast.csv
- Final project output
- Contains forecasted demand and recommended inventory levels

---

## Project Workflow

1. Raw data is loaded from `retail_sales.csv`
2. Data cleaning and feature engineering is done using `cleaning.py`
3. Cleaned data is stored in SQLite and analyzed using `sql_code.py`
4. Business KPIs are generated and saved as CSV
5. Demand forecasting and inventory planning is performed using `inventory.py`
6. Final output is produced for business decision-making

---

## Final Outcome
- Cleaned, business-ready retail dataset
- SQL-based sales performance KPIs
- Demand forecast for each product
- Inventory recommendations to support data-driven decisions

---

## Tools & Technologies
- Python
- Pandas
- SQLite
- SQL
- VS Code

---
