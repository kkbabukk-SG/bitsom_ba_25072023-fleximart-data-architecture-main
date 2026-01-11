import pandas as pd
from datetime import datetime


# -----------------------------
# EXTRACT
# -----------------------------
def read_csv_files():
    customers = pd.read_csv("data/customers_raw.csv", sep=None, engine="python")
    products = pd.read_csv("data/products_raw.csv", sep=None, engine="python")
    sales = pd.read_csv("data/sales_raw.csv", sep=None, engine="python")

    # normalize column names
    for df in [customers, products, sales]:
        df.columns = df.columns.str.strip().str.lower()

    return customers, products, sales

# -----------------------------
# TRANSFORM – CUSTOMERS
# -----------------------------
def clean_customers(df):
    print("Customers columns:", df.columns)

    report = {}
    report["initial_rows"] = len(df)

    df = df.dropna(subset=["email"])
    df = df.drop_duplicates(subset=["email"])

    df["phone"] = df["phone"].astype(str).str.replace(r"\D", "", regex=True)

    df["registration_date"] = pd.to_datetime(
        df["registration_date"],
        errors="coerce",
        dayfirst=True
    )

    report["final_rows"] = len(df)

    return df, report

    print("Customers columns:", df.columns)

    report = {}
    report["initial_rows"] = len(df)

    # drop rows without email
    df = df.dropna(subset=["email"])

    # remove duplicate emails
    df = df.drop_duplicates(subset=["email"])

    # clean phone numbers
    df["phone"] = df["phone"].astype(str).str.replace(r"\D", "", regex=True)

    # parse dates safely
    df["registration_date"] = pd.to_datetime(
        df["registration_date"],
        errors="coerce",
        dayfirst=True
    )

    report["final_rows"] = len(df)

    return df, report

    report = {}

    report["initial_rows"] = len(df)

    # remove rows with missing email
    df = df.dropna(subset=["email"])
    report["removed_missing_email"] = report["initial_rows"] - len(df)

    # remove duplicate emails
    before = len(df)
    df = df.drop_duplicates(subset=["email"])
    report["removed_duplicate_email"] = before - len(df)

    # standardize phone numbers (keep digits only)
    df["phone"] = df["phone"].astype(str).str.replace(r"\D", "", regex=True)

    # parse registration_date safely
    df["registration_date"] = pd.to_datetime(
        df["registration_date"],
        errors="coerce",
        dayfirst=True
    )

    report["final_rows"] = len(df)

    return df, report


# -----------------------------
# TRANSFORM – PRODUCTS
# -----------------------------
def clean_products(df):
    report = {}

    report["initial_rows"] = len(df)

    df = df.drop_duplicates(subset=["product_id"])

    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["category"] = df["category"].str.strip().str.title()

    report["final_rows"] = len(df)

    return df, report


# -----------------------------
# TRANSFORM – SALES
# -----------------------------
def clean_sales(df):
    report = {}

    report["initial_rows"] = len(df)

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["sale_date"] = pd.to_datetime(
        df["sale_date"],
        errors="coerce",
        dayfirst=True
    )

    df = df.dropna(subset=["customer_id", "product_id", "sale_date"])

    report["final_rows"] = len(df)

    return df, report


# -----------------------------
# LOAD (CSV OUTPUT)
# -----------------------------
def save_clean_data(customers, products, sales):
    customers.to_csv("data/customers_clean.csv", index=False)
    products.to_csv("data/products_clean.csv", index=False)
    sales.to_csv("data/sales_clean.csv", index=False)


# -----------------------------
# MAIN PIPELINE
# -----------------------------
def main():
    print("🚀 Starting ETL Pipeline")

    customers, products, sales = read_csv_files()

    clean_cust, cust_report = clean_customers(customers)
    clean_prod, prod_report = clean_products(products)
    clean_sales_df, sales_report = clean_sales(sales)

    save_clean_data(clean_cust, clean_prod, clean_sales_df)

    print("\n📊 ETL REPORT")
    print("Customers:", cust_report)
    print("Products:", prod_report)
    print("Sales:", sales_report)

    print("\n✅ ETL Pipeline completed successfully")


if __name__ == "__main__":
    main()
