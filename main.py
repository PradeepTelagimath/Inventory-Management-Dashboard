# INVENTORY MANAGEMENT DASHBOARD PROJECT
# Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# PHASE 1: CREATE / LOAD DATASET
# -------------------------------

np.random.seed(42)

n = 100

data = {
    "Product": [f"Product_{i}" for i in range(n)],
    "Category": np.random.choice(["Electronics", "Clothing", "Grocery", "Furniture"], n),
    "Supplier": np.random.choice(["Supplier_A", "Supplier_B", "Supplier_C", "Supplier_D"], n),
    "Warehouse": np.random.choice(["W1", "W2", "W3"], n),
    "Stock": np.random.randint(0, 200, n),
    "Price": np.random.randint(50, 2000, n),
    "Sales": np.random.randint(0, 150, n),
    "Purchase_Date": pd.date_range(start="2024-01-01", periods=n, freq="D")
}

df = pd.DataFrame(data)

# -------------------------------
# PHASE 2: DATA CLEANING
# -------------------------------

df.drop_duplicates(inplace=True)
df.fillna(0, inplace=True)

df["Stock"] = pd.to_numeric(df["Stock"])
df["Price"] = pd.to_numeric(df["Price"])
df["Sales"] = pd.to_numeric(df["Sales"])

df["Total_Sales"] = df["Sales"] * df["Price"]
df["Stock_Remaining"] = df["Stock"] - df["Sales"]
df["Inventory_Value"] = df["Stock"] * df["Price"]

df["Reorder_Status"] = df["Stock_Remaining"].apply(
    lambda x: "Reorder" if x < 20 else "OK"
)

# -------------------------------
# PHASE 3: KPI CALCULATIONS
# -------------------------------

total_products = df["Product"].nunique()
total_categories = df["Category"].nunique()
total_suppliers = df["Supplier"].nunique()
total_inventory_value = df["Inventory_Value"].sum()
total_stock = df["Stock"].sum()
total_sales_value = df["Total_Sales"].sum()

low_stock = df[df["Stock_Remaining"] < 20]
out_of_stock = df[df["Stock_Remaining"] <= 0]

fast_moving = df.sort_values(by="Sales", ascending=False).head(10)
slow_moving = df.sort_values(by="Sales", ascending=True).head(10)

# -------------------------------
# PHASE 4: PRINT KPIs
# -------------------------------

print("\n===== INVENTORY KPIs =====")
print("Total Products:", total_products)
print("Total Categories:", total_categories)
print("Total Suppliers:", total_suppliers)
print("Total Inventory Value:", total_inventory_value)
print("Total Stock:", total_stock)
print("Total Sales Value:", total_sales_value)
print("Low Stock Items:", len(low_stock))
print("Out of Stock Items:", len(out_of_stock))

# -------------------------------
# PHASE 5: VISUAL DASHBOARD
# -------------------------------

sns.set_style("whitegrid")

# 1. Stock by Category
plt.figure(figsize=(8,5))
sns.barplot(x="Category", y="Stock", data=df, estimator=sum)
plt.title("Stock by Category")
plt.xticks(rotation=45)
plt.show(block=True)

# 2. Sales by Category
plt.figure(figsize=(8,5))
sns.barplot(x="Category", y="Total_Sales", data=df, estimator=sum)
plt.title("Sales by Category")
plt.xticks(rotation=45)
plt.show(block=True)

# 3. Top 10 Products by Sales
plt.figure(figsize=(10,5))
sns.barplot(x="Product", y="Sales", data=fast_moving)
plt.title("Top 10 Fast Moving Products")
plt.xticks(rotation=90)
plt.show(block=True)

# 4. Inventory Value Distribution
plt.figure(figsize=(7,5))
sns.histplot(df["Inventory_Value"], bins=20, kde=True)
plt.title("Inventory Value Distribution")
plt.show(block=True)

# 5. Warehouse Stock Distribution
plt.figure(figsize=(7,5))
sns.barplot(x="Warehouse", y="Stock", data=df, estimator=sum)
plt.title("Warehouse-wise Stock Distribution")
plt.show(block=True)

# 6. Reorder Status Pie Chart
plt.figure(figsize=(6,6))
df["Reorder_Status"].value_counts().plot.pie(autopct="%1.1f%%")
plt.title("Reorder Status Distribution")
plt.ylabel("")
plt.show(block=True)