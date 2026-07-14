import pandas as pd
import colorama

# ==========================================
#        SALES DATA ANALYSIS SYSTEM
# ==========================================

print(
    f"{colorama.Fore.GREEN}{colorama.Style.BRIGHT}"
    "==================== SALES DATA ANALYSIS SYSTEM ===================="
    f"{colorama.Style.RESET_ALL}"
)

# ==========================================
# Load CSV Files
# ==========================================

sales = pd.read_csv("D:\Coding\Python Project\Pandas\Sales Data Analysis System\sales.csv")
products = pd.read_csv("D:\Coding\Python Project\Pandas\Sales Data Analysis System\products.csv")
customers = pd.read_csv("D:\Coding\Python Project\Pandas\Sales Data Analysis System\customers.csv")


# ==========================================
# Exploratory Data Analysis (EDA)
# ==========================================

def overview(df, title):
    print(
        f"\n{colorama.Fore.CYAN}{colorama.Style.BRIGHT}"
        f"================ {title} ================"
        f"{colorama.Style.RESET_ALL}"
    )

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns)

    print("\nData Types:")
    print(df.dtypes)

    print("\nInformation:")
    df.info()

    print("\nStatistics:")
    print(df.describe(include="all"))


overview(customers, "CUSTOMERS DATA")
overview(products, "PRODUCTS DATA")
overview(sales, "SALES DATA")


# ==========================================
# Data Cleaning Check
# ==========================================

def inspect(df, title):
    print(
        f"\n{colorama.Fore.YELLOW}{colorama.Style.BRIGHT}"
        f"========== {title} =========="
        f"{colorama.Style.RESET_ALL}"
    )

    print("\nMissing Values:")
    print(df.isnull())

    print("\nTotal Missing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated())

    print("\nTotal Duplicates:")
    print(df.duplicated().sum())


inspect(customers, "CUSTOMERS")
inspect(products, "PRODUCTS")
inspect(sales, "SALES")


# ==========================================
# Merge Data
# ==========================================

sales_customer = pd.merge(customers, sales, on="CustomerID")

final_data = pd.merge(sales_customer, products, on="ProductID")


# ==========================================
# Revenue Calculation
# ==========================================

final_data["Revenue"] = final_data["Price"] * final_data["Quantity"]

final_data["Net Revenue"] = (
    final_data["Revenue"] - final_data["Discount"]
)


# ==========================================
# Business Analysis
# ==========================================

best_product = final_data.groupby("ProductName")["Net Revenue"].sum()

best_city = final_data.groupby("City")["Net Revenue"].sum()

best_customer = final_data.groupby("CustomerName")["Net Revenue"].sum()

best_category = final_data.groupby("Category")["Net Revenue"].sum()

most_sold_product = final_data.groupby("ProductName")["Quantity"].sum()


print(
    f"\n{colorama.Fore.GREEN}{colorama.Style.BRIGHT}"
    "================ SALES ANALYSIS REPORT ================"
    f"{colorama.Style.RESET_ALL}"
)

print(f"\nTotal Revenue Before Discount : {final_data['Revenue'].sum()}")

print(f"Total Revenue After Discount  : {final_data['Net Revenue'].sum()}")

print(
    f"\nHighest Revenue Product : {best_product.idxmax()}"
)
print(
    f"Revenue                 : {best_product.max()}"
)

print(
    f"\nHighest Revenue City    : {best_city.idxmax()}"
)
print(
    f"Revenue                 : {best_city.max()}"
)

print(
    f"\nBest Customer           : {best_customer.idxmax()}"
)
print(
    f"Spent                   : {best_customer.max()}"
)

print(
    f"\nBest Category           : {best_category.idxmax()}"
)
print(
    f"Revenue                 : {best_category.max()}"
)

print(
    f"\nMost Sold Product       : {most_sold_product.idxmax()}"
)
print(
    f"Quantity Sold           : {most_sold_product.max()}"
)

print(
    f"\nAverage Net Revenue     : {final_data['Net Revenue'].mean():.2f}"
)

print(
    f"Total Discount Given    : {final_data['Discount'].sum()}"
)


# ==========================================
# Export Report
# ==========================================

final_data.to_csv("report.csv", index=False)

print(
    f"\n{colorama.Fore.GREEN}{colorama.Style.BRIGHT}"
    "Project Completed Successfully!"
    f"{colorama.Style.RESET_ALL}"
)

print(
    f"{colorama.Fore.CYAN}"
    "Final report saved as: report.csv"
    f"{colorama.Style.RESET_ALL}"
)