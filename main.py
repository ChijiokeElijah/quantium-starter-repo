import csv
import pandas as pd


# df0 = pd.read_csv('data/daily_sales_data_0.csv')
# df1 = pd.read_csv('data/daily_sales_data_1.csv')
# df2 = pd.read_csv('data/daily_sales_data_2.csv')



# df0['product'] = df0['product'].str.strip().str.lower()
# df0 = df0[df0['product'] == 'pink morsel']



# df1['product'] = df1['product'].str.strip().str.lower()
# df1 = df1[df1['product'] == 'pink morsel']
# df1.to_csv("df1.csv", index=False)

# df2['product'] = df2['product'].str.strip().str.lower()
# df2 = df2[df2['product'] == 'pink morsel']
# df2.to_csv("df2.csv", index=False)

# df0 = df0.drop('product', axis=1)
# df1 = df1.drop('product', axis=1)
# df2 = df2.drop('product', axis=1)

# df0.to_csv("df0.csv", index=False)
# df1.to_csv("df1.csv", index=False)
# df2.to_csv("df2.csv", index=False)


# df0['price'] = df0['price'].str.replace('$', '', regex=False)
# df0['price'] = df0['price'].astype(float)

# df0['price'] = pd.to_numeric(df0['price'], errors='coerce')
# df0['quantity'] = pd.to_numeric(df0['quantity'], errors='coerce')

# df0['sale'] = df0['price'] * df0['quantity']

# df0.to_csv("df0.csv", index=False)

# df0['price'] = df0['price'].str.replace('$', '', regex=False)
# df0['price'] = df0['price'].astype(float)

# df1['price'] = df1['price'].str.replace('$', '', regex=False)
# df1['price'] = df1['price'].astype(float)

# df2['price'] = df2['price'].str.replace('$', '', regex=False)
# df2['price'] = df2['price'].astype(float)

# print(df0.dtypes)

# df0['sale'] = df0['price'] * df0['quantity']
# df1['sale'] = df1['price'] * df1['quantity']
# df2['sale'] = df2['price'] * df2['quantity']

# df0 = pd.read_csv('df0.csv')
df1 = pd.read_csv('df1.csv')
df2 = pd.read_csv('df2.csv')


# df0 = df0.drop('quantity', axis=1)
# df0 = df0.drop('price', axis=1)

# df1 = df1.drop('quantity', axis=1)
# df1 = df1.drop('price', axis=1)

df1 = df1.drop('product', axis=1)

# df2 = df2.drop('quantity', axis=1)
# df2 = df2.drop('price', axis=1)

df2 = df2.drop('product', axis=1)


# df0.to_csv("df0.csv", index=False)
df1.to_csv("df1.csv", index=False)
df2.to_csv("df2.csv", index=False)