import sqlite3
import pandas as pd

conn = sqlite3.connect("data/sysco.db")

# drop tables if they already exist
conn.execute("DROP TABLE IF EXISTS customer")
conn.execute("DROP TABLE IF EXISTS general_info")

# run setup.sql
with open("data/setup.sql", "r") as f:
    conn.executescript(f.read())

print("Tables created successfully!")

# query_1 = """
# SELECT Cust_ID, Week, SUM(Revenue) AS total_revenue, SUM(Cases) AS total_cases
# FROM customer
# GROUP BY Cust_ID, Week
# """

# query_2 = """
# SELECT 
#     Cust_ID,
#     AVG(weekly_revenue) AS avg_weekly_revenue
# FROM (
#     SELECT 
#         Cust_ID,
#         Week,
#         SUM(Revenue) AS weekly_revenue
#     FROM customer
#     GROUP BY Cust_ID, Week
# ) t
# GROUP BY Cust_ID;"""

# query_3 = """SELECT 
#     g.Cust_ID,
#     c.Customer_Name,
#     g.State,
#     g.Cuisine,
#     g.Tenure
# FROM general_info g
# LEFT JOIN (
#     SELECT DISTINCT Cust_ID, Customer_Name
#     FROM customer
# ) c
# ON g.Cust_ID = c.Cust_ID;"""

# query_4 = """
# SELECT 
#     g.Cuisine,
#     AVG(weekly_revenue) AS avg_weekly_revenue
# FROM (
#     SELECT 
#         Cust_ID,
#         Week,
#         SUM(Revenue) AS weekly_revenue
#     FROM customer
#     GROUP BY Cust_ID, Week
# ) c
# JOIN general_info g
# ON c.Cust_ID = g.Cust_ID
# GROUP BY g.Cuisine;
# """

df = pd.read_sql(query, conn)

print("\nQuery result:")
print(df)

conn.close()