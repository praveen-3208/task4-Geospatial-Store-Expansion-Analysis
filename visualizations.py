
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("customer_sales.csv")
city = pd.read_csv("city_analysis.csv")

sns.set_theme(style="whitegrid")

# Chart 1: Total sales by city
plt.figure(figsize=(10, 6))
sales_data = city.sort_values("total_sales", ascending=True)

plt.barh(sales_data["city"], sales_data["total_sales"])
plt.title("Total Sales by City")
plt.xlabel("Total Sales")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("sales_by_city.png", dpi=300)
plt.show()

# Chart 2: Total demand by city
plt.figure(figsize=(10, 6))
demand_data = city.sort_values("total_demand", ascending=True)

plt.barh(demand_data["city"], demand_data["total_demand"])
plt.title("Customer Demand by City")
plt.xlabel("Total Demand Score")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("demand_by_city.png", dpi=300)
plt.show()

# Chart 3: Sales distribution
plt.figure(figsize=(9, 5))
plt.hist(df["sales"], bins=30, edgecolor="black")
plt.title("Distribution of Customer Sales")
plt.xlabel("Sales")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("sales_distribution.png", dpi=300)
plt.show()

# Chart 4: Demand vs Sales
plt.figure(figsize=(9, 6))
plt.scatter(df["demand_score"], df["sales"], alpha=0.5)
plt.title("Customer Demand vs Sales")
plt.xlabel("Demand Score")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("demand_vs_sales.png", dpi=300)
plt.show()

print("All charts created successfully!")
print("1. sales_by_city.png")
print("2. demand_by_city.png")
print("3. sales_distribution.png")
print("4. demand_vs_sales.png")
