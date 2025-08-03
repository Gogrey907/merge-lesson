import pandas as pd

import os
print("Current Directory:", os.getcwd())

def load_data(file_path):
    try:    
        data = pd.read_csv(file_path)
        return data
    except Exception as e:
        print(f"Error Loading Data: {e}")
        return
    

def main():
    sales_path = "merge-lesson/sales.csv"
    products_path = "merge-lesson/products.csv"
    sales_df = load_data(sales_path)
    products_df = load_data(products_path)
    if sales_df is None or products_df is None:
        return

    if not pd.api.types.is_datetime64_any_dtype(sales_df['Date']):
        sales_df['Date'] = pd.to_datetime(sales_df['Date'], errors='coerce')


    

    merged_df = pd.merge(sales_df, products_df, on="Product", how="left")
    merged_df["Expected_Revenue"] = merged_df["Price"] * merged_df["Quantity"]
    # Solution - merged_df['Expected_Revenue'] = merged_df['Price']
    
    merged_df['Month'] = merged_df['Date'].dt.to_period('M')
    monthly_revenue = merged_df.groupby('Month')["Expected_Revenue"].sum()
    customer_revenue = merged_df.groupby('Customer')["Expected_Revenue"].sum()
    product_revenue = merged_df.groupby('Product')["Expected_Revenue"].sum()


    total_sales = sales_df.groupby('Customer')['Amount'].sum()
    group_by_customer_product = sales_df.groupby(['Customer', 'Product'])['Amount'].sum()
    group_by_customer_product_count = sales_df.groupby(['Customer', 'Product'])['Amount'].count()
    sales_df['Month'] = sales_df['Date'].dt.to_period('M')
    total_sales_by_month = sales_df.groupby('Month')['Amount'].sum()
    top_spender = sales_df.groupby('Customer')['Amount'].sum().nlargest(1)
    pivot_table = sales_df.pivot_table(values='Amount', index='Product', columns='Customer', aggfunc='sum', fill_value=0)
    print(pivot_table)
    print("Script executed successfully.")
    print("\nTotal Sales by Customer:\n", total_sales)
    print("\nTotal Sales by Month:\n", total_sales_by_month)
    print("\nTop Spender:\n", top_spender)
    print("\nCustomer-wise Revenue:\n", customer_revenue)
    print("\nMonthly Revenue:\n", monthly_revenue)
    print("\nProduct-wise Revenue:\n", product_revenue)
    print("Merged Header:\n", merged_df.head())

    return pivot_table

if __name__ == "__main__":
    main()
    