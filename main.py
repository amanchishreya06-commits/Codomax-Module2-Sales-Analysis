
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")

print("Sales Data:")
print(df)

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nTotal Sales:")
print(df[["Product", "Total_Sales"]])

print("\nOverall Sales:")
print(df["Total_Sales"].sum())

# Sales by City
city_sales = df.groupby("City")["Total_Sales"].sum()

print("\nSales by City:")
print(city_sales)

# Product-wise Sales Analysis
product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nProduct-wise Sales:")
print(product_sales)

# Best-selling product
best_product = product_sales.idxmax()

print("\nBest-Selling Product:")
print(best_product)

# Product-wise Sales Graph
plt.figure(figsize=(8, 5))
plt.bar(product_sales.index, product_sales.values)
plt.title("Product-wise Sales")
plt.xlabel("Products")
plt.ylabel("Total Sales")
plt.close()

# Monthly Sales Analysis
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Monthly Sales Graph
plt.figure(figsize=(8, 5))
plt.bar(monthly_sales.index.astype(str), monthly_sales.values)
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.savefig("monthly_sales.png")
plt.show()
