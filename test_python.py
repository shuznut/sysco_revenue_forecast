import sqlite3
import pandas as pd

# connect to database
conn = sqlite3.connect("data/sysco.db")

# load tables into pandas
customer = pd.read_sql("SELECT * FROM customer", conn)
general_info = pd.read_sql("SELECT * FROM general_info", conn)

print("Customer Table")
print(customer)

print("\nGeneral Info Table")
print(general_info)

# ---------------------------------------------------
# 1️⃣ Total revenue and cases per week per customer
# ---------------------------------------------------

print("\n1. Revenue and cases per week per customer")

result1 = customer.groupby(['Cust_ID','Week']).agg({
    'Revenue':'sum',
    'Cases':'sum'
}).reset_index()

print(result1)


# ---------------------------------------------------
# 2️⃣ Average weekly revenue per customer
# ---------------------------------------------------

print("\n2. Average weekly revenue per customer")

weekly = customer.groupby(['Cust_ID','Week'])['Revenue'].sum().reset_index()

result2 = weekly.groupby('Cust_ID')['Revenue'].mean().reset_index(name='avg_weekly_revenue')

print(result2)


# ---------------------------------------------------
# 3️⃣ Add customer name to general info table
# ---------------------------------------------------

print("\n3. Add customer name to general info")

customer_names = customer[['Cust_ID','Customer_Name']].drop_duplicates()

result3 = general_info.merge(customer_names, on='Cust_ID', how='left')

print(result3)


# ---------------------------------------------------
# 4️⃣ Average weekly revenue per cuisine
# ---------------------------------------------------

print("\n4. Average weekly revenue per cuisine")

weekly = customer.groupby(['Cust_ID','Week'])['Revenue'].sum().reset_index()

merged = weekly.merge(general_info, on='Cust_ID')

result4 = merged.groupby('Cuisine')['Revenue'].mean().reset_index(name='avg_weekly_revenue')

print(result4)


conn.close()