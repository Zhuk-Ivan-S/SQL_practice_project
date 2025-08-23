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
plt.title('Most used fuel type')
plt.xticks(rotation = 45)
plt.show()

# Create a bar chart and see High costed Cars and Low costed Cars (Price)
query = 'Select make, model, price from auto_clean Group by model order by price'
df_price = pd.read_sql_query(query,conn)
# Top 10 most expensive cars and top 10 of the cheapest cars
print('Top 10 expensive cars: \n',df_price.tail(10))
print('Top 10 cheapest cars: \n',df_price.head(10))
# Show in bar chart subplots
df_price['Auto_F_name'] = df_price['make']+ ' ' + df_price['model']
plt.figure(figsize=(15,7))
top_10_exp = df_price.tail(10)
top_10_chip = df_price.head(10)
plt.subplot(1,2,1)
bars = plt.bar(data = top_10_exp, x = 'Auto_F_name', height='price', color = 'gold')
plt.bar_label(bars, fmt='%.1f')
plt.title('Top 10 expensive cars ')
plt.xlabel('Model of Car')
plt.xticks(rotation = 90)
plt.ylabel('Price (Euro)')
plt.subplot(1,2,2)
bars1 = plt.bar(data = top_10_chip, x = 'Auto_F_name', height='price',color = 'silver')
plt.bar_label(bars1, fmt = '%.1f')
plt.title('Top 10 cheap Cars ')
plt.xlabel('Model of Car')
plt.xticks(rotation = 90)
plt.ylabel('Price (Euro)')
plt.tight_layout()
plt.show()

# Pie charts for offerType
query = 'SELECT year, count(*) as year_count from auto_clean group by year'
df_year = pd.read_sql_query(query, conn)
print(df_year.head())
plt.figure(figsize=(10,6))
labels = df_year['year']
sizes = df_year['year_count']
plt.pie( sizes, labels=labels, autopct='%1.1f%%')
plt.title('Year of Cars')
plt.show()

#and pie chart for offer type in market
query = 'SELECT offerType, count(*) as count_OFFER from auto_clean group by offerType'
df_offer = pd.read_sql_query(query, conn)
print(df_offer.head())
plt.figure(figsize=(10,6))
sizes = df_offer['count_OFFER']
labels = df_offer['offerType']
plt.pie(sizes, labels=labels, autopct='%1.1f%%')
plt.title('Offer Type of Cars in market')
plt.legend()
plt.show()

#For next steps in analyse lets understand correlation of values in data
print(df.describe())
# Take just numerical data values
df_num = df.select_dtypes('int64', 'float64')
print(df_num)
# Thats take a key value id of cars, lets drop it
df_num = df_num.drop('Unnamed: 0', axis =1)
print(df_num.corr())
plt.figure(figsize = (10,6))
sns.heatmap(df_num.corr(),annot=True)
plt.show()

conn.close()