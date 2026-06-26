import pandas as pd
import sqlite3

df = pd.read_excel('Dataset for Data Analytics Project 3.xlsx')

conn = sqlite3.connect(':memory:')

df.to_sql('orders', conn, index=False)

def run_query(query_name, sql_query):
    print(f"\n--- {query_name} ---")
    result = pd.read_sql_query(sql_query, conn)
    print(result.to_string())
    return result

select_query = """
SELECT 
    OrderID, 
    Date, 
    Product, 
    TotalPrice 
FROM orders 
LIMIT 5;
"""
run_query("Basic SELECT Query", select_query)

where_query = """
SELECT 
    OrderID, 
    CustomerID, 
    Product, 
    PaymentMethod, 
    TotalPrice 
FROM orders 
WHERE OrderStatus = 'Delivered' 
  AND TotalPrice > 1000;
"""
run_query("Filtering with WHERE", where_query)

select_query = """
SELECT 
    OrderID, 
    Product, 
    Quantity, 
    TotalPrice 
FROM orders 
ORDER BY TotalPrice DESC 
LIMIT 10;
"""
run_query("Top 10 Largest Orders (ORDER BY)", select_query)

aggregate_query = """
SELECT 
    COUNT(OrderID) AS Total_Orders,
    SUM(TotalPrice) AS Total_Revenue,
    AVG(TotalPrice) AS Average_Order_Value,
    AVG(ItemsInCart) AS Average_Cart_Size
FROM orders;
"""
run_query("Overall KPIs (Aggregations)", aggregate_query)

groupby_query = """
SELECT 
    Product, 
    COUNT(OrderID) AS Units_Sold_Transactions, 
    SUM(Quantity) AS Total_Items_Sold,
    SUM(TotalPrice) AS Total_Revenue 
FROM orders 
GROUP BY Product 
ORDER BY Total_Revenue DESC;
"""
run_query("Product Performance (GROUP BY)", groupby_query)

combined_query = """
SELECT 
    ReferralSource, 
    COUNT(OrderID) AS Total_Successful_Orders, 
    SUM(TotalPrice) AS Generated_Revenue,
    AVG(TotalPrice) AS Avg_Order_Value
FROM orders 
WHERE OrderStatus != 'Cancelled' AND OrderStatus != 'Returned'
GROUP BY ReferralSource 
HAVING Total_Successful_Orders >= 5
ORDER BY Generated_Revenue DESC;
"""
run_query("Marketing Channel ROI (Master Query)", combined_query)
