
import pandas as pd

# Load datasets
customers = pd.read_csv("customer_sales.csv")
stores = pd.read_csv("existing_stores.csv")

# Calculate customer demand and sales by city
city_summary = customers.groupby("city").agg(
    customer_count=("customer_id", "count"),
    total_sales=("sales", "sum"),
    average_sales=("sales", "mean"),
    total_demand=("demand_score", "sum"),
    average_demand=("demand_score", "mean")
).reset_index()

# Count existing stores in each city
store_counts = stores.groupby("city").size().reset_index(name="store_count")

# Merge customer analysis and store counts
analysis = city_summary.merge(store_counts, on="city", how="left")

# Cities without stores get store_count = 0
analysis["store_count"] = analysis["store_count"].fillna(0).astype(int)

# Calculate customer-to-store ratio
analysis["customers_per_store"] = analysis.apply(
    lambda row: row["customer_count"] / row["store_count"]
    if row["store_count"] > 0 else row["customer_count"],
    axis=1
)

# Flag cities without existing stores
analysis["store_presence"] = analysis["store_count"].apply(
    lambda x: "No Existing Store" if x == 0 else "Existing Store"
)

# Rank cities based on total demand
analysis = analysis.sort_values(
    "total_demand", ascending=False
).reset_index(drop=True)

# Expansion opportunity ranking
analysis["demand_rank"] = analysis["total_demand"].rank(
    ascending=False, method="min"
).astype(int)

analysis["expansion_priority"] = analysis.apply(
    lambda row: "High Priority"
    if row["store_count"] == 0 and row["demand_rank"] <= 5
    else "Medium Priority"
    if row["store_count"] == 0
    else "Existing Coverage",
    axis=1
)

# Display analysis
print("\n========== STORE EXPANSION ANALYSIS ==========\n")

print(
    analysis[
        [
            "city",
            "customer_count",
            "total_sales",
            "total_demand",
            "store_count",
            "store_presence",
            "expansion_priority"
        ]
    ].round(2).to_string(index=False)
)

# Identify cities without stores
opportunities = analysis[
    analysis["store_count"] == 0
].sort_values("total_demand", ascending=False)

print("\n========== POTENTIAL EXPANSION CITIES ==========\n")

print(
    opportunities[
        ["city", "customer_count", "total_sales", "total_demand", "expansion_priority"]
    ].round(2).to_string(index=False)
)

# Save results
analysis.to_csv("expansion_opportunity_analysis.csv", index=False)
opportunities.to_csv("recommended_expansion_cities.csv", index=False)

print("\nAnalysis completed!")
print("Created expansion_opportunity_analysis.csv")
print("Created recommended_expansion_cities.csv")
