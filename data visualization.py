import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
# %matplotlib inline
#Create Sales Dataset
np.random.seed(42)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

categories = ["Electronics", "Furniture", "Clothing", "Food"]
regions = ["North", "South", "East", "West"]

data = []

for month in months:
    for category in categories:
        for region in regions:
            sales = np.random.randint(5000, 25000)
            profit = int(sales * np.random.uniform(0.10, 0.30))

            data.append([
                month, category, region, sales, profit
            ])

df = pd.DataFrame(data, columns=[
    "Month", "Category", "Region", "Sales", "Profit"
])

df.head()

print("Dataset Shape:", df.shape)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

#Calculate Important KPIs

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
average_sales = df["Sales"].mean()
total_orders = len(df)

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Average Sales:", round(average_sales, 2))
print("Total Records:", total_orders)

# Data Visualizations
# Monthly Sales Analysis

monthly_sales = df.groupby("Month")["Sales"].sum()
monthly_sales = monthly_sales.reindex(months)

plt.figure(figsize=(12, 5))
plt.plot(months, monthly_sales, marker="o")

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.show()

# Category-wise Sales

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(9, 5))
category_sales.plot(kind="bar")

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=30)
plt.show()

# Region-wise Sales

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(7, 7))
plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct="%1.1f%%"
)

plt.title("Region-wise Sales Distribution")
plt.show()

# Profit Analysis

plt.figure(figsize=(10, 5))

sns.barplot(
     data=df,
    x="Category",
    y="Profit",
    estimator=sum
)

plt.title("Category-wise Profit Analysis")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.show()

# Advanced Visualization – Heatmap

pivot_data = df.pivot_table(
    values="Sales",
    index="Category",
    columns="Region",
    aggfunc="sum"
)

plt.figure(figsize=(9, 5))

sns.heatmap(
    pivot_data,
    annot=True,
    fmt=".0f",
    cmap="YlGnBu"
)

plt.title("Sales Performance Heatmap")
plt.show()

# Professional Dashboard

fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# Monthly Sales
axes[0, 0].plot(months, monthly_sales, marker="o")
axes[0, 0].set_title("Monthly Sales")

# Category Sales
category_sales.plot(
    kind="bar",
    ax=axes[0, 1]
)
axes[0, 1].set_title("Category Sales")

# Region Sales
region_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=axes[1, 0]
)
axes[1, 0].set_title("Region Sales")
axes[1, 0].set_ylabel("")

# Profit
df.groupby("Category")["Profit"].sum().plot(
    kind="bar",
    ax=axes[1, 1]
)
axes[1, 1].set_title("Category Profit")

plt.suptitle(
    "SALES PERFORMANCE DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout()
plt.savefig("Sales_Dashboard.png", dpi=300)
plt.show()

# Business Insights

best_category = category_sales.idxmax()
best_region = region_sales.idxmax()
best_month = monthly_sales.idxmax()

print("BUSINESS INSIGHTS")

print("Best Selling Category:", best_category)
print("Highest Sales Region:", best_region)
print("Highest Sales Month:", best_month)

print("Total Revenue:", total_sales)
print("Total Profit:", total_profit)