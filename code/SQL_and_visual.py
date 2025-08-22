import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

path = '../data/auto_clean.csv'
df = pd.read_csv(path)

conn = sqlite3.connect('database.db')
df.to_sql('auto_clean',conn, if_exists = 'replace', index = False)
# calculate how mane rows has the Data
query = 'SELECT count(*) from auto_clean'
df_count = pd.read_sql_query(query, conn)
print(df_count)

# Group by Product company and make visualization info in pie chart for understanding of
# majors (top 10) maker companies by number of cars
query = 'SELECT make, COUNT(*) as count_makers from auto_clean GROUP BY make ORDER BY count_makers DESC '
df_make = pd.read_sql_query(query, conn)
print(df_make.head(10))
plt.figure(figsize = (10,6))
sizes = df_make['count_makers'].head(10)
labels = df_make['make'].head(10)
plt.pie(sizes, labels=labels, autopct = '%1.1f%%')
plt.title('Top 10 makers in percentage')
plt.show()

#Create bar chart for finding fuel type (Gasoline/Diesel)
query = 'Select fuel, COUNT(*) from auto_clean GROUP BY fuel'
df_fuel = pd.read_sql_query(query, conn)
print(df_fuel)
plt.figure(figsize=(10,6))
plt.bar(data = df_fuel, x = 'fuel', height='COUNT(*)')
plt.show()
conn.close()