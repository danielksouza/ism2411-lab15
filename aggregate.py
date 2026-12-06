# ISM2411 Lab 15 - Aggregate & Chart (Capstone Warm-up)
# Name: Daniel
#
# SELF-ASSESSMENT
#
# Q1: Could someone get the key finding in 10 seconds?
# I think most of them can. Each chart has a title that names what it shows, and
# axis labels with units, so the main finding is easy to spot. The monthly
# trend is the one I'd improve first, since a note on the peak month would help.
#
# Q2: Findings as numbers with context
# Revenue by region: South drove $575,323 in revenue, which is 58% above the
# regional average of $363,626.
# Monthly trend: December was the peak month at $198,798, which is 31% above the
# monthly average of $151,511.
# Order size: the median order was $143 but the mean was $389, so a few big
# orders pull the average up and the median is the better "typical" number.
#
# Q3: What felt difficult?
# The hardest part was getting the charts to look right, like showing all 12
# months on the x-axis and formatting the dollar amounts. It took some trial and
# error, but I know the same steps will carry over to the capstone.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("Loaded", df.shape[0], "rows")


# =============================================================================
# Exercise 1: Q1 - Which region brings in the most revenue?
# =============================================================================
by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(by_region["region"], by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

top = by_region.iloc[0]
print(f"Q1: {top['region']} is the top region with ${top['revenue']:,.2f} in revenue.")
# Finding: South is the top region with $575,322.98 in revenue.


# =============================================================================
# Exercise 2: Q2 - How does revenue change month to month?
# =============================================================================
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(9, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="darkgreen")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend (2025)")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

peak = monthly.loc[monthly["revenue"].idxmax()]
avg_month = monthly["revenue"].mean()
pct_above = (peak["revenue"] / avg_month - 1) * 100
print(f"Q2: Month {int(peak['month'])} was the peak at ${peak['revenue']:,.2f}, "
      f"{pct_above:.1f}% above the monthly average of ${avg_month:,.2f}.")
# Finding: December (month 12) peaked at $198,798.23, about 31.2% above average.


# =============================================================================
# Exercise 3 + 5: Q3 - What does a typical order look like? (Seaborn version)
# =============================================================================
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, color="darkorange")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()

print(f"Q3: median order = ${df['revenue'].median():,.2f}, mean order = ${df['revenue'].mean():,.2f}")
# Finding: the distribution is right-skewed (a long tail of big orders). The mean
# ($388.99) is much higher than the median ($143.00), so an analyst should use the
# median to describe a typical order, since a few large orders inflate the mean.

# Seaborn vs. matplotlib (Exercise 5): this histogram used sns.histplot instead of
# plt.hist. The Seaborn version needed about the same amount of code, but the
# default style looks cleaner and it picks a nicer-looking bar outline and color
# handling without any extra setup.


# =============================================================================
# Exercise 4: Q4 - Which product categories drive the most revenue?
# =============================================================================
# Chart choice: a horizontal bar chart, because I'm comparing a number across
# categories, and the category names are long, so they are easier to read on the
# y-axis. Sorting the bars makes the ranking obvious at a glance.
by_cat = df.groupby("product_category")["revenue"].sum().sort_values()

plt.figure(figsize=(8, 5))
plt.barh(by_cat.index, by_cat.values, color="slateblue")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()

best_cat = by_cat.index[-1]
print(f"Q4: {best_cat} leads with ${by_cat.iloc[-1]:,.2f}, "
      f"{by_cat.iloc[-1] / by_cat.sum() * 100:.1f}% of all revenue.")
# Finding: Electronics leads with $587,680.48, about 32% of all revenue.


# =============================================================================
# Exercise 6: Multiple aggregations
# =============================================================================
region_stats = df.groupby("region")["revenue"].agg(total_revenue="sum", order_count="count")
region_stats["avg_order_value"] = region_stats["total_revenue"] / region_stats["order_count"]
print(region_stats)
print("Most orders:", region_stats["order_count"].idxmax())
print("Highest average order value:", region_stats["avg_order_value"].idxmax())
# Answer: South has the most orders (1,457). North has the highest average order
# value ($423.03), so South wins on volume while North's orders are worth more.