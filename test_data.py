import pandas as pd

df = pd.read_csv('yield_df.csv')
print("Columns:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nData types:")
print(df.dtypes)
print("\nUnique values in Area (first 20):")
print(df['Area'].unique()[:20])
print("\nUnique values in Item (first 10):")
print(df['Item'].unique()[:10])
