
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import calendar

# Oliver Gilmore
# ISM2411 Lab 15
# Aggregate and Chart - Capstone Warm-up

BASE = Path(__file__).resolve().parent
CHARTS = BASE / "charts"
CHARTS.mkdir(exist_ok=True)

df = pd.read_csv(BASE / "data" / "clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

sns.set_theme(style="whitegrid")

# ==========================================
# Q1: Revenue by region
# Which region generates the most revenue?
# ==========================================

region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(10, 6))
plt.bar(
    region_revenue["region"],
    region_revenue["revenue"],
    color="steelblue"
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(CHARTS / "q1_revenue_by_region.png")
plt.close()

top_region = region_revenue.iloc[0]["region"]
top_revenue = region_revenue.iloc[0]["revenue"]
average_region = region_revenue["revenue"].mean()
region_percent = (
    (top_revenue - average_region) / average_region
) * 100

q1_finding = (
    f"{top_region} generated the most revenue at "
    f"${top_revenue:,.2f}, which was "
    f"{region_percent:.2f}% above the regional average."
)

print("\nQ1: Revenue by Region")
print(region_revenue)
print(q1_finding)


# ==========================================
# Q2: Monthly revenue trend
# Which month generates the most revenue?
# ==========================================

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

plt.figure(figsize=(10, 6))
plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="darkgreen",
    linewidth=2
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(
    range(1, 13),
    list(calendar.month_abbr)[1:]
)
plt.tight_layout()
plt.savefig(CHARTS / "q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
monthly_average = monthly_revenue.mean()

percent_above = (
    (peak_revenue - monthly_average)
    / monthly_average
) * 100

q2_finding = (
    f"{calendar.month_name[peak_month]} had the highest "
    f"revenue at ${peak_revenue:,.2f}, which was "
    f"{percent_above:.2f}% above the monthly average."
)

print("\nQ2: Monthly Revenue Trend")
print(monthly_revenue)
print(q2_finding)


# ==========================================
# Q3: Order size distribution
# What does a typical customer order look like?
# ==========================================
# Q5: Seaborn version
# This replaces the Matplotlib histogram.
# Seaborn makes the histogram easier to style
# and adds clear outlines between the bins.

plt.figure(figsize=(10, 6))
sns.histplot(
    data=df,
    x="revenue",
    bins=20,
    color="purple",
    edgecolor="white"
)
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(CHARTS / "q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
skewness = df["revenue"].skew()

if skewness > 0.5:
    distribution = "right-skewed"
    measure = "median"
elif skewness < -0.5:
    distribution = "left-skewed"
    measure = "median"
else:
    distribution = "approximately symmetric"
    measure = "mean"

q3_finding = (
    f"The mean order size was ${mean_order:,.2f} "
    f"and the median was ${median_order:,.2f}. "
    f"The distribution is {distribution}, making "
    f"the {measure} a useful measure of typical order size."
)

print("\nQ3: Order Size Distribution")
print(f"Mean: ${mean_order:,.2f}")
print(f"Median: ${median_order:,.2f}")
print(f"Skewness: {skewness:.2f}")
print(q3_finding)


# ==========================================
# Q4: Custom business question
# Which region has the highest average order value?
# ==========================================
# I chose a bar chart because it makes it easy
# to compare average customer spending across
# different regions. This could help a business
# decide where to focus its marketing efforts.

average_orders = (
    df.groupby("region")["revenue"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
plt.bar(
    average_orders.index,
    average_orders.values,
    color="darkorange"
)
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig(CHARTS / "q4_custom.png")
plt.close()

print("\nQ4: Average Order Value by Region")
print(average_orders)

print(
    f"{average_orders.idxmax()} had the highest "
    f"average order value at "
    f"${average_orders.max():,.2f}."
)


# ==========================================
# Q6: Multiple aggregations
# ==========================================

regional_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "size")
)

regional_summary["average_order_value"] = (
    regional_summary["total_revenue"]
    / regional_summary["order_count"]
)

most_orders = regional_summary["order_count"].idxmax()
highest_average = (
    regional_summary["average_order_value"].idxmax()
)

print("\nQ6: Multiple Aggregations")
print(regional_summary)

print(
    f"{most_orders} had the most orders with "
    f"{regional_summary.loc[most_orders, 'order_count']:,}."
)

print(
    f"{highest_average} had the highest average "
    f"order value at "
    f"${regional_summary.loc[highest_average, 'average_order_value']:,.2f}."
)


# ==========================================
# Q7: Code organization
# Each chart has its own section and
# business question in the comments above.
# ==========================================


# ==========================================
# Self-Assessment
# ==========================================

# Question 1:
# I believe the charts are easy to understand because
# each chart has a clear title and labeled axes.
# The bar charts make comparisons between regions
# easy, while the line chart shows changes in revenue
# throughout the year.

# Question 2:
# The findings below include actual numbers and
# context calculated directly from the dataset.

print("\nSelf-Assessment Question 2")
print(q1_finding)
print(q2_finding)
print(q3_finding)

# Question 3:
# One of the more difficult parts of this lab was
# figuring out which chart was best for each business
# question. Once I understood how to group the data
# and calculate the revenue, creating the charts
# became much easier.

print("\nLab 15 Complete.")
print("All four charts have been saved.")
