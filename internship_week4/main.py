# 




# ==========================================
# E-COMMERCE SALES ANALYSIS PROJECT
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

# ------------------------------------------
# Enable UTF-8 output (important for ₹ symbol)
# ------------------------------------------
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# ------------------------------------------
# Create folders
# ------------------------------------------
os.makedirs("visualizations", exist_ok=True)
os.makedirs("report", exist_ok=True)

try:
    # ==========================================
    # LOAD DATASET
    # ==========================================

    df = pd.read_csv("data/sales_data.csv")

    print("\n===== DATASET LOADED SUCCESSFULLY =====\n")
    print(df.head())

    # ==========================================
    # CHECK MISSING VALUES
    # ==========================================

    print("\n===== MISSING VALUES =====\n")
    print(df.isnull().sum())

    # Remove missing values if any
    df.dropna(inplace=True)

    # ==========================================
    # BASIC SALES ANALYSIS
    # ==========================================

    total_sales = df["Total_Sales"].sum()
    average_sales = df["Total_Sales"].mean()

    print("\n===== SALES ANALYSIS =====")
    print(f"Total Sales: ₹{total_sales:,.2f}")
    print(f"Average Sales: ₹{average_sales:,.2f}")

    # ==========================================
    # SALES BY PRODUCT (BAR CHART)
    # ==========================================

    product_sales = df.groupby("Product")["Total_Sales"].sum()

    plt.figure(figsize=(8, 5))
    product_sales.plot(
        kind="bar",
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Total Sales (₹)")
    plt.xticks(rotation=0)

    plt.tight_layout()

    plt.savefig(
        "visualizations/sales_by_product.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

    # ==========================================
    # DAILY SALES TREND (LINE CHART)
    # ==========================================

    df["Date"] = pd.to_datetime(df["Date"])

    daily_sales = df.groupby("Date")["Total_Sales"].sum()

    plt.figure(figsize=(10, 5))

    daily_sales.plot(
        kind="line",
        marker="o",
        color="green",
        linewidth=2
    )

    plt.title("Daily Sales Trend")
    plt.xlabel("Date")
    plt.ylabel("Sales (₹)")
    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        "visualizations/daily_sales_trend.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

    # ==========================================
    # REGION DISTRIBUTION (PIE CHART)
    # ==========================================

    region_distribution = df["Region"].value_counts()

    plt.figure(figsize=(7, 7))

    region_distribution.plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Region Distribution")
    plt.ylabel("")

    plt.tight_layout()

    plt.savefig(
        "visualizations/region_distribution.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

    # ==========================================
    # INSIGHTS
    # ==========================================

    highest_product = product_sales.idxmax()
    highest_product_sales = product_sales.max()

    highest_sales_day = daily_sales.idxmax()
    highest_sales_amount = daily_sales.max()

    # ==========================================
    # REPORT GENERATION
    # ==========================================

    report = f"""
=========================================
E-COMMERCE SALES ANALYSIS REPORT
=========================================

TOTAL SALES
-----------
₹{total_sales:,.2f}

AVERAGE SALES
-------------
₹{average_sales:,.2f}

TOP PERFORMING PRODUCT
----------------------
{highest_product}

Revenue Generated:
₹{highest_product_sales:,.2f}

HIGHEST SALES DAY
-----------------
{highest_sales_day.date()}

Sales Amount:
₹{highest_sales_amount:,.2f}

KEY INSIGHTS
------------
1. {highest_product} generated the highest revenue.
2. Total revenue generated was ₹{total_sales:,.2f}.
3. Average sales per transaction were ₹{average_sales:,.2f}.
4. The highest sales were recorded on {highest_sales_day.date()}.
5. Regional distribution helps identify strong markets.
6. Visualizations provide a clear overview of business performance.

FILES GENERATED
---------------
1. sales_by_product.png
2. daily_sales_trend.png
3. region_distribution.png
4. project_report.txt

Project Completed Successfully.
"""

    with open(
        "report/project_report.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(report)

    # ==========================================
    # SUCCESS MESSAGE
    # ==========================================

    print("\n===== PROJECT COMPLETED SUCCESSFULLY =====")
    print("Charts saved in 'visualizations' folder.")
    print("Report saved in 'report' folder.")

except FileNotFoundError:
    print("\nError: Dataset file not found.")
    print("Make sure 'sales_data.csv' exists inside the 'data' folder.")

except KeyError as e:
    print(f"\nColumn Error: {e}")
    print("Check whether the required columns exist in the dataset.")

except Exception as e:
    print(f"\nUnexpected Error: {e}")