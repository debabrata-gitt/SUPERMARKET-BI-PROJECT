import pandas as pd
import matplotlib.pyplot as plt
# Load dataset
df = pd.read_csv("Sales_Data.CSV")

# Display dataset
print("SUPERMARKET SALES DATA")
print(df)

# Display dataset

# Calculate total sales
total_sales = df["Sales"].sum()

# Calculate total profit
total_profit = df["Profit"].sum()

print("\nTotal Sales:", total_sales)
print("Total Profit:", total_profit)


# Category-wise Sales Chart
category_sales = df.groupby("Category")["Sales"].sum()
ax = category_sales.plot(
    kind="bar",
    title="Category-wise Sales Analysis",
    xlabel="Category",
    ylabel="Total Sales",
    figsize=(9, 5)
)

# Add sales values above bars
for bar in ax.patches:
    height = bar.get_height()

    ax.annotate(
        f'{height:,.0f}',
        (bar.get_x() + bar.get_width() / 2, height),
        ha="center",
        va="bottom",
        fontsize=11
    )

plt.tight_layout()
plt.show()
