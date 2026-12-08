import pandas as pd
import matplotlib.pyplot as plt

# LOAD CLEANED DATA

try:
    df = pd.read_excel(
        r"C:/Users/shaik/OneDrive/Documents/interactive-dashboard-development/DATA/cleaned/cleaned_dashboard_data.xlsx"
    )

except Exception as e:
    print("Error:", e)
    exit()

print("===== DASHBOARD ANALYSIS =====")

# TOTAL SALES

if 'Sales' in df.columns:
    print("\nTotal Sales:")
    print(df['Sales'].sum())

# TOTAL PROFIT

if 'Profit' in df.columns:
    print("\nTotal Profit:")
    print(df['Profit'].sum())

# SALES BY REGION

if 'Region' in df.columns and 'Sales' in df.columns:

    region_sales = df.groupby('Region')['Sales'].sum()

    print("\nSales By Region:")
    print(region_sales)

    region_sales.plot(kind='bar')

    plt.title("Sales By Region")
    plt.xlabel("Region")
    plt.ylabel("Sales")

    plt.show()

# SALES BY CATEGORY

if 'Category' in df.columns and 'Sales' in df.columns:

    category_sales = df.groupby('Category')['Sales'].sum()

    print("\nSales By Category:")
    print(category_sales)

print("\nDashboard Analysis Completed Successfully")
