
import pandas as pd

# Load the customer sales dataset
df = pd.read_csv("customer_sales.csv")

# Basic dataset information
print("\n========== DATASET OVERVIEW ==========")
print("Total customer records:", len(df))
print("Number of cities:", df["city"].nunique())
print("\nFirst 5 records:")
print(df.head())

# Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Overall sales analysis
print("\n========== SALES SUMMARY ==========")
print("Total sales:", round(df["sales"].sum(), 2))
print("Average sales per customer:", round(df["sales"].mean(), 2))
print("Maximum sale:", round(df["sales"].max(), 2))
print("Minimum sale:", round(df["sales"].min(), 2))

# City-wise analysis
city_analysis = df.groupby("city").agg(
    customer_count=("customer_id", "count"),
    total_sales=("sales", "sum"),
    average_sales=("sales", "mean"),
    average_demand=("demand_score", "mean"),
    total_demand=("demand_score", "sum")
).reset_index()

# Sort cities by demand
city_analysis = city_analysis.sort_values(
    by="total_demand", ascending=False
)

print("\n========== CITY-WISE ANALYSIS ==========")
print(city_analysis.round(2).to_string(index=False))

# Save city summary to CSV
city_analysis.to_csv("city_analysis.csv", index=False)

print("\nCity analysis saved to city_analysis.csv")

# Top 3 cities by demand
print("\n========== TOP 3 CITIES BY DEMAND ==========")
print(city_analysis[["city", "total_demand"]].head(3).to_string(index=False))

# Top 3 cities by sales
top_sales = city_analysis.sort_values(
    by="total_sales", ascending=False
).head(3)

print("\n========== TOP 3 CITIES BY SALES ==========")
print(top_sales[["city", "total_sales"]].round(2).to_string(index=False))

print("\nAnalysis completed successfully!")
