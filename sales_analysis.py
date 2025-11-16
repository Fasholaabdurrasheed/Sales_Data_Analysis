import pandas as pd
def analyze_sales(df):
    sales_by_category = df.groupby("Product Category")["Sales Amount"].sum()
    print("\nTotal Sales by Category:\n", sales_by_category)
    df["Month"] = pd.to_datetime(df["Date"]).dt.month
    monthly_sales = df.groupby("Month")["Sales Amount"].sum()
    print("\nMonthly Sales Trend:\n", monthly_sales)