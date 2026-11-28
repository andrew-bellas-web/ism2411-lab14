
# Self-Assessment Questions
# 1. Filling in the missing values is most ambiguous because
# it affects how accurate the data is. I also would want to
# know why the values are missing before filling them in.

# 2. My comments should explain why each cleaning decision
# was made so it can be understood by someone else

# 3. I was very surprised that the maximum quantity sold was 9999.
# This was a placeholder that could overstate the sales revenue. 
# I also noticed there was a negative revenue from returns.


import pandas as pd

# Exercise 1
df = pd.read_csv('data/messy_sales.csv')

df.info()
print(df.isnull().sum())
# Data quality issues:
# Order ID has 31 missing values.
# Quantity Sold has 94 missing values.
# Unit Price is stored as a string but should be a float.

# Exercise 2
df.columns = df.columns.str.lower().str.replace(' ', '_')

print(df.columns.tolist())

# Exercise 3
print(df.shape)

# Fill missing quantities with the mean to retain sales records.
df['quantity_sold'] = df['quantity_sold'].fillna(
    df['quantity_sold'].mean()
)

# Drop rows missing essential information needed to identify orders.
df = df.dropna(subset=['order_id', 'order_date'])

print(df.shape)
print(df.isnull().sum())

# Exercise 4
df['order_date'] = pd.to_datetime(
    df['order_date'], errors='coerce'
)

print(df['order_date'].isna().sum())

df['unit_price'] = df['unit_price'].str.replace(
    '$', '', regex=False
).str.replace(',', '', regex=False).astype(float)

df['quantity_sold'] = df['quantity_sold'].astype(int)

df['revenue'] = (
    df['unit_price'] * df['quantity_sold']
).round(2)

print(df.dtypes)

# Exercise 5
print(df.duplicated().sum())

# Remove duplicate rows to avoid counting the same sale twice.
df = df.drop_duplicates()

print(df.shape)

# Exercise 6
print(df.describe())

# Negative revenue may represent customer returns.
# A quantity of 9999 is suspicious because it is a placeholder
# rather than an actual sales quantity.

# Remove placeholder quantities to avoid overstating sales.
# Keep negative revenues because they represent real returns.
df = df[df['quantity_sold'] != 9999]

print(df.shape)

# Exercise 7
df.to_csv('data/clean_sales.csv', index=False)

# Reload the CSV to check the data types.
cleaned = pd.read_csv('data/clean_sales.csv')
cleaned.info()

# Parse dates because CSV files do not preserve datetime types.
cleaned = pd.read_csv(
    'data/clean_sales.csv', parse_dates=['order_date']
)
cleaned.info()