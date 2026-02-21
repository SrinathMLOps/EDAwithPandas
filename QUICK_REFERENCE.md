# 🚀 EDA Quick Reference Guide

## ⚡ Essential Commands

### Data Loading
```python
import pandas as pd

# CSV
df = pd.read_csv('file.csv')

# Excel
df = pd.read_excel('file.xlsx')

# SQL
import sqlite3
conn = sqlite3.connect('database.db')
df = pd.read_sql('SELECT * FROM table', conn)
```

### Data Inspection
```python
df.head()           # First 5 rows
df.tail()           # Last 5 rows
df.shape            # (rows, columns)
df.columns          # Column names
df.dtypes           # Data types
df.info()           # Structure info
df.describe()       # Statistics
```

### Data Cleaning
```python
# Missing values
df.isnull().sum()                    # Count missing
df.fillna(0)                         # Fill with 0
df.fillna(df.mean())                 # Fill with mean
df.fillna(method='ffill')            # Forward fill
df.dropna()                          # Drop rows with NaN
df.dropna(subset=['col'])            # Drop if col is NaN

# Column operations
df.rename(columns={'old': 'new'})    # Rename
df.drop(columns=['col'])             # Drop column
df.drop_duplicates()                 # Remove duplicates
```

### Data Selection
```python
df['column']                         # Select column
df[['col1', 'col2']]                # Select multiple
df.loc[0]                           # Select by label
df.iloc[0]                          # Select by position
df[df['col'] > 5]                   # Filter rows
df.query('col > 5')                 # Query syntax
```

### Data Transformation
```python
# Apply function
df['new'] = df['col'].apply(lambda x: x * 2)

# Group by
df.groupby('col')['value'].sum()
df.groupby('col').agg({'val': 'sum', 'val2': 'mean'})

# Pivot table
df.pivot_table(index='col1', columns='col2', values='val', aggfunc='sum')

# Merge
pd.merge(df1, df2, on='key', how='inner')  # inner, left, right, outer

# Concatenate
pd.concat([df1, df2])                      # Vertical
pd.concat([df1, df2], axis=1)              # Horizontal
```

### Data Visualization
```python
import matplotlib.pyplot as plt

# Histogram
df['col'].hist()
plt.show()

# Boxplot
df.boxplot(column='col', by='category')
plt.show()

# Bar chart
df.groupby('col')['val'].sum().plot(kind='bar')
plt.show()

# Line chart
df.plot(x='date', y='value', kind='line')
plt.show()

# Scatter plot
df.plot(x='col1', y='col2', kind='scatter')
plt.show()
```

## 📊 Common Aggregations

```python
.sum()              # Total
.mean()             # Average
.median()           # Middle value
.min()              # Minimum
.max()              # Maximum
.count()            # Count non-null
.std()              # Standard deviation
.var()              # Variance
.nunique()          # Unique count
.value_counts()     # Frequency count
```

## 🎯 Data Types

```python
int64       # Integer
float64     # Decimal
object      # String/Text
datetime64  # Date/Time
bool        # True/False
category    # Categorical

# Convert types
df['col'].astype(int)
pd.to_datetime(df['col'])
df['col'].astype('category')
```

## 🔄 Merge Types

```python
# INNER: Only matching
pd.merge(df1, df2, on='key', how='inner')

# LEFT: All from left + matching from right
pd.merge(df1, df2, on='key', how='left')

# RIGHT: All from right + matching from left
pd.merge(df1, df2, on='key', how='right')

# OUTER: All from both
pd.merge(df1, df2, on='key', how='outer')
```

## 📈 Chart Selection Guide

```
Distribution    → Histogram, Boxplot
Comparison      → Bar Chart, Column Chart
Trend           → Line Chart, Area Chart
Relationship    → Scatter Plot
Composition     → Pie Chart, Stacked Bar
Correlation     → Heatmap
```

## 💡 Best Practices

```python
# 1. Always backup original data
df_original = df.copy()

# 2. Check data quality first
df.isnull().sum()
df.dtypes
df.describe()

# 3. Handle missing data appropriately
# Numerical: mean, median, 0
# Categorical: mode, 'Unknown'

# 4. Document your code
# Calculate total with discount
df['total'] = df['price'] * df['qty'] * 0.9

# 5. Use meaningful names
customer_orders = df.groupby('customer')['orders'].sum()

# 6. Chain operations carefully
result = (df
    .dropna()
    .groupby('category')['sales']
    .sum()
    .sort_values(ascending=False)
)
```

## 🔍 Common Patterns

### Pattern 1: Load, Clean, Analyze
```python
# Load
df = pd.read_csv('data.csv')

# Clean
df = df.dropna()
df['date'] = pd.to_datetime(df['date'])

# Analyze
summary = df.groupby('category')['sales'].sum()
print(summary)
```

### Pattern 2: Filter and Aggregate
```python
# Filter
high_value = df[df['price'] > 1000]

# Aggregate
summary = high_value.groupby('product').agg({
    'quantity': 'sum',
    'price': 'mean'
})
```

### Pattern 3: Merge and Enrich
```python
# Merge
enriched = pd.merge(orders, customers, on='customer_id')

# Calculate
enriched['total'] = enriched['price'] * enriched['quantity']

# Summarize
summary = enriched.groupby('customer_name')['total'].sum()
```

### Pattern 4: Pivot and Visualize
```python
# Pivot
pivot = df.pivot_table(
    index='product',
    columns='region',
    values='sales',
    aggfunc='sum'
)

# Visualize
pivot.plot(kind='bar', stacked=True)
plt.show()
```

## 🎨 Styling Output

```python
# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 100)
pd.set_option('display.width', None)
pd.set_option('display.precision', 2)

# Format numbers
df['price'].map('${:,.2f}'.format)

# Style DataFrame
df.style.highlight_max(color='lightgreen')
df.style.background_gradient(cmap='viridis')
```

## 🚨 Common Errors & Solutions

### Error 1: KeyError
```python
# Problem
df['colum']  # Typo in column name

# Solution
print(df.columns)  # Check exact names
df['column']       # Use correct name
```

### Error 2: ValueError (shapes don't match)
```python
# Problem
df['new'] = [1, 2, 3]  # Wrong length

# Solution
df['new'] = pd.Series([1, 2, 3], index=df.index)
```

### Error 3: TypeError (wrong data type)
```python
# Problem
df['text_col'].mean()  # Can't average text

# Solution
df['numeric_col'].mean()  # Use numeric column
```

### Error 4: SettingWithCopyWarning
```python
# Problem
subset = df[df['col'] > 5]
subset['new'] = 10  # Warning!

# Solution
subset = df[df['col'] > 5].copy()
subset['new'] = 10  # No warning
```

## 📝 Cheat Sheet Summary

### Load Data
```python
pd.read_csv() | pd.read_excel() | pd.read_sql()
```

### Inspect Data
```python
.head() | .tail() | .info() | .describe() | .dtypes
```

### Clean Data
```python
.isnull() | .fillna() | .dropna() | .rename() | .drop()
```

### Transform Data
```python
.apply() | .groupby() | .pivot_table() | .merge() | .concat()
```

### Visualize Data
```python
.hist() | .boxplot() | .plot(kind='bar') | .plot(kind='line')
```

---

**Keep this guide handy for quick reference during your EDA work!**
