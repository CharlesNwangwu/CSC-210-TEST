import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

if not os.path.exists("charts"):
    os.makedirs("charts")

np.random.seed(42)

rows = 1000

sale_ids = range(1, rows + 1)
dates = pd.date_range(start="2023-01-01", periods=rows, freq="D")
fruits = np.random.choice(["Apple", "Banana", "Orange", "Mango", "Grapes", "Pineapple"], rows)
regions = np.random.choice(["North", "South", "East", "West"], rows)
quantities = np.random.randint(1, 100, rows)
unit_prices = np.random.randint(50, 500, rows)  # price per unit in currency
total_sales = quantities * unit_prices
salespersons = np.random.choice(["Alice", "Bob", "Charlie", "David", "Ella"], rows)
customer_type = np.random.choice(["Retail", "Wholesale"], rows)

df = pd.DataFrame({
    "Sale_ID": sale_ids,
    "Date": dates,
    "Fruit": fruits,
    "Region": regions,
    "Quantity": quantities,
    "Unit_Price": unit_prices,
    "Total_Sales": total_sales,
    "Salesperson": salespersons,
    "Customer_Type": customer_type
})

df.to_csv("main.csv", index=False)

print(f"Dataset saved as main.csv with {len(df)} rows")

# 9 Charts

# 1. Histogram - Quantity sold
plt.figure()
df["Quantity"].hist(bins=20, color='skyblue', edgecolor='black')
plt.title("Histogram of Quantity Sold")
plt.xlabel("Quantity")
plt.ylabel("Frequency")
plt.savefig("charts/hist_quantity.png")

# 2. Bar Chart - Fruit counts
plt.figure()
df["Fruit"].value_counts().plot(kind="bar", color='orange')
plt.title("Number of Sales by Fruit")
plt.xlabel("Fruit")
plt.ylabel("Count")
plt.savefig("charts/bar_fruit_counts.png")

# 3. Bar Chart - Total Sales by Region
plt.figure()
df.groupby("Region")["Total_Sales"].sum().plot(kind="bar", color='green')
plt.title("Total Sales by Region")
plt.ylabel("Total Sales")
plt.savefig("charts/bar_region_sales.png")

# 4. Line Chart - Sales over time
plt.figure()
df.groupby("Date")["Total_Sales"].sum().plot(kind="line", color='purple')
plt.title("Total Sales Over Time")
plt.ylabel("Total Sales")
plt.savefig("charts/line_sales_over_time.png")

# 5. Scatter Plot - Quantity vs Total Sales
plt.figure()
plt.scatter(df["Quantity"], df["Total_Sales"], alpha=0.5, color='red')
plt.title("Quantity vs Total Sales")
plt.xlabel("Quantity")
plt.ylabel("Total Sales")
plt.savefig("charts/scatter_quantity_vs_sales.png")

# 6. Pie Chart - Customer Type
plt.figure()
df["Customer_Type"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Customer Type Distribution")
plt.ylabel("")
plt.savefig("charts/pie_customer_type.png")

# 7. Box Plot - Unit Price by Fruit
plt.figure()
df.boxplot(column="Unit_Price", by="Fruit", grid=False)
plt.title("Unit Price by Fruit")
plt.suptitle("")
plt.savefig("charts/box_unit_price_by_fruit.png")

# 8. Horizontal Bar - Sales by Salesperson
plt.figure()
df.groupby("Salesperson")["Total_Sales"].sum().sort_values().plot(kind="barh", color='cyan')
plt.title("Total Sales by Salesperson")
plt.xlabel("Total Sales")
plt.savefig("charts/hbar_salesperson.png")

# 9. Pictogram Style (Simple bar chart for fruit sales)
plt.figure()
df["Fruit"].value_counts().plot(kind="bar", color='pink')
plt.title("Pictogram Style: Fruit Sales")
plt.xlabel("Fruit")
plt.ylabel("Count")
plt.savefig("charts/pictogram_fruit_sales.png")

print("All 9 charts saved in 'charts' folder")
