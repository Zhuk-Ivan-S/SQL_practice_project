import pandas as pd
import numpy as np

path = '../data/autoscout24-germany-dataset.csv'
df = pd.read_csv(path)
# Structure of Data and columns of Data
print(df.head())
print('Name of columns: ',df.columns)
# Duplicated and missing values
print('\nNumber of duplicated values in Data: \n', df.duplicated())
print('\nNumber of missing values in Data: \n', df.isnull().sum())
# First of all this Data has to much duplicated values, lest clean that
# Most of duplicates are in end(tail) of Data
print(df.tail())
df_clean = df.drop_duplicates()
# And check
print(df_clean.duplicated())
print(df_clean.tail())
# The Data has some missing values ( model, gear, hp )
# For analyse sometimes use average values or frequency and replace missing values
# But for model or gear thats danger, that is original data and better that not change
# Try to fill horse power (hp) for another cars with frequency
frequency = df_clean['hp'].value_counts().idxmax()
df_clean['hp'].replace(np.nan, frequency, inplace = True)
print(df_clean.isnull().sum())
# And save cleaned info in csv file named 'auto_clean.csv'
df_clean.to_csv('../data/auto_clean.csv')
