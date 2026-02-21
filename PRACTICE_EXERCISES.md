# 🎯 EDA Practice Exercises

## 📚 How to Use This Guide

Each exercise includes:
- 🎯 **Objective**: What you'll learn
- 📝 **Task**: What to do
- 💡 **Hint**: Guidance if you're stuck
- ✅ **Solution**: Complete answer (try first!)

---

## 🟢 Beginner Level

### Exercise 1: Load and Inspect Data
**🎯 Objective**: Learn to load data and perform basic inspection

**📝 Task**:
1. Load the `sample_orders.csv` file
2. Display the first 10 rows
3. Check the shape (rows and columns)
4. Display all column names
5. Check data types of all columns

**💡 Hint**:
```python
import pandas as pd
df = pd.read_csv('sample_orders.csv')
# Use .head(), .shape, .columns, .dtypes
```

**✅ Solution**:
```python
import pandas as pd

# 1. Load data
df = pd.read_csv('sample_orders.csv')

# 2. First 10 rows
print(df.head(10))

# 3. Shape
print(f"Shape: {df.shape}")

# 4. Column names
print(f"Columns: {df.columns.tolist()}")

# 5. Data types
print(df.dtypes)
```

---

### Exercise 2: Basic Statistics
**🎯 Objective**: Calculate summary statistics

**📝 Task**:
1. Calculate the mean price
2. Find the maximum quantity
3. Count total number of orders
4. Get summary statistics for all numerical columns

**💡 Hint**:
```python
# Use .mean(), .max(), .count(), .describe()
```

**✅ Solution**:
```python
# 1. Mean price
mean_price = df['Price'].mean()
print(f"Average Price: ${mean_price:.2f}")

# 2. Maximum quantity
max_qty = df['Quantity'].max()
print(f"Maximum Quantity: {max_qty}")

# 3. Total orders
total_orders = df['OrderID'].count()
print(f"Total Orders: {total_orders}")

# 4. Summary statistics
print(df.describe())
```

---

### Exercise 3: Filter Data
**🎯 Objective**: Learn to filter rows based on conditions

**📝 Task**:
1. Find all orders with quantity greater than 1
2. Find all orders from the 'North' region
3. Find all 'Laptop' orders
4. Find orders with price greater than $500

**💡 Hint**:
```python
# Use boolean indexing: df[df['column'] condition]
```

**✅ Solution**:
```python
# 1. Quantity > 1
high_qty = df[df['Quantity'] > 1]
print(f"Orders with quantity > 1: {len(high_qty)}")

# 2. North region
north_orders = df[df['Region'] == 'North']
print(f"North region orders: {len(north_orders)}")

# 3. Laptop orders
laptop_orders = df[df['Product'] == 'Laptop']
print(f"Laptop orders: {len(laptop_orders)}")

# 4. Price > $500
expensive = df[df['Price'] > 500]
print(f"Orders > $500: {len(expensive)}")
```

---

## 🟡 Intermediate Level

### Exercise 4: Handle Missing Data
**🎯 Objective**: Practice cleaning data with missing values

**📝 Task**:
1. Create a copy of the dataframe
2. Introduce missing values: Set row 2's Quantity to NaN
3. Check how many missing values exist
4. Fill the missing Quantity with 0
5. Verify no missing values remain

**💡 Hint**:
```python
import numpy as np
df_copy = df.copy()
df_copy.loc[2, 'Quantity'] = np.nan
```

**✅ Solution**:
```python
import numpy as np

# 1. Create copy
df_copy = df.copy()

# 2. Introduce missing value
df_copy.loc[2, 'Quantity'] = np.nan

# 3. Check missing values
print("Missing values:")
print(df_copy.isnull().sum())

# 4. Fill missing values
df_copy['Quantity'].fillna(0, inplace=True)

# 5. Verify
print("\nAfter filling:")
print(df_copy.isnull().sum())
```

---

### Exercise 5: Create Calculated Columns
**🎯 Objective**: Learn to create new columns with calculations

**📝 Task**:
1. Create a 'TotalAmount' column (Quantity × Price)
2. Create a 'Discount' column (10% if quantity > 1, else 0%)
3. Create a 'FinalAmount' column (TotalAmount - Discount)
4. Display the new columns

**💡 Hint**:
```python
df['TotalAmount'] = df['Quantity'] * df['Price']
df['Discount'] = df['Quantity'].apply(lambda x: ...)
```

**✅ Solution**:
```python
# 1. Total Amount
df['TotalAmount'] = df['Quantity'] * df['Price']

# 2. Discount
df['Discount'] = df['Quantity'].apply(
    lambda x: 0.10 if x > 1 else 0
)

# 3. Final Amount
df['FinalAmount'] = df['TotalAmount'] * (1 - df['Discount'])

# 4. Display
print(df[['OrderID', 'Quantity', 'Price', 'TotalAmount', 'Discount', 'FinalAmount']])
```

---

### Exercise 6: Group and Aggregate
**🎯 Objective**: Practice groupby operations

**📝 Task**:
1. Calculate total quantity sold per product
2. Calculate average price per region
3. Count number of orders per product
4. Find total sales (Quantity × Price) per region

**💡 Hint**:
```python
df.groupby('column')['value'].sum()
```

**✅ Solution**:
```python
# 1. Total quantity per product
qty_by_product = df.groupby('Product')['Quantity'].sum()
print("Quantity by Product:")
print(qty_by_product)

# 2. Average price per region
avg_price_region = df.groupby('Region')['Price'].mean()
print("\nAverage Price by Region:")
print(avg_price_region)

# 3. Order count per product
orders_by_product = df.groupby('Product')['OrderID'].count()
print("\nOrders by Product:")
print(orders_by_product)

# 4. Total sales per region
df['Sales'] = df['Quantity'] * df['Price']
sales_by_region = df.groupby('Region')['Sales'].sum()
print("\nSales by Region:")
print(sales_by_region)
```

---

## 🔴 Advanced Level

### Exercise 7: Pivot Table Analysis
**🎯 Objective**: Create multi-dimensional summaries

**📝 Task**:
1. Create a pivot table showing total sales by Product (rows) and Region (columns)
2. Fill missing values with 0
3. Add row and column totals
4. Find which product-region combination has highest sales

**💡 Hint**:
```python
pivot = df.pivot_table(
    index='Product',
    columns='Region',
    values='Sales',
    aggfunc='sum',
    fill_value=0
)
```

**✅ Solution**:
```python
# 1. Create pivot table
df['Sales'] = df['Quantity'] * df['Price']
pivot = df.pivot_table(
    index='Product',
    columns='Region',
    values='Sales',
    aggfunc='sum',
    fill_value=0
)

print("Sales by Product and Region:")
print(pivot)

# 2. Already filled with 0

# 3. Add totals
pivot['Total'] = pivot.sum(axis=1)
pivot.loc['Total'] = pivot.sum(axis=0)
print("\nWith Totals:")
print(pivot)

# 4. Find highest
pivot_no_total = pivot.drop('Total').drop('Total', axis=1)
max_value = pivot_no_total.max().max()
location = pivot_no_total.stack().idxmax()
print(f"\nHighest sales: ${max_value:.2f} at {location}")
```

---

### Exercise 8: Merge DataFrames
**🎯 Objective**: Combine data from multiple sources

**📝 Task**:
1. Create a customer info dataframe with CustomerName, Email, MembershipLevel
2. Merge it with the orders dataframe
3. Calculate total spending per membership level
4. Find which membership level generates most revenue

**💡 Hint**:
```python
customer_info = pd.DataFrame({...})
merged = pd.merge(df, customer_info, on='CustomerName', how='left')
```

**✅ Solution**:
```python
# 1. Create customer info
customer_info = pd.DataFrame({
    'CustomerName': ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Brown', 'Charlie Wilson'],
    'Email': ['john@email.com', 'jane@email.com', 'bob@email.com', 'alice@email.com', 'charlie@email.com'],
    'MembershipLevel': ['Gold', 'Silver', 'Bronze', 'Gold', 'Silver']
})

# 2. Merge
df['Sales'] = df['Quantity'] * df['Price']
merged = pd.merge(df, customer_info, on='CustomerName', how='left')

print("Merged Data:")
print(merged[['OrderID', 'CustomerName', 'MembershipLevel', 'Sales']].head())

# 3. Total spending per membership level
spending_by_level = merged.groupby('MembershipLevel')['Sales'].sum()
print("\nSpending by Membership Level:")
print(spending_by_level)

# 4. Highest revenue level
top_level = spending_by_level.idxmax()
top_revenue = spending_by_level.max()
print(f"\nTop membership level: {top_level} (${top_revenue:.2f})")
```

---

### Exercise 9: Time Series Analysis
**🎯 Objective**: Work with date/time data

**📝 Task**:
1. Convert OrderDate to datetime type
2. Extract day of week from OrderDate
3. Calculate total sales per day
4. Find which day of week has highest sales

**💡 Hint**:
```python
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df['DayOfWeek'] = df['OrderDate'].dt.day_name()
```

**✅ Solution**:
```python
# 1. Convert to datetime
df['OrderDate'] = pd.to_datetime(df['OrderDate'])

# 2. Extract day of week
df['DayOfWeek'] = df['OrderDate'].dt.day_name()

# 3. Sales per day
df['Sales'] = df['Quantity'] * df['Price']
daily_sales = df.groupby('OrderDate')['Sales'].sum()
print("Daily Sales:")
print(daily_sales)

# 4. Sales by day of week
dow_sales = df.groupby('DayOfWeek')['Sales'].sum()
print("\nSales by Day of Week:")
print(dow_sales)

best_day = dow_sales.idxmax()
best_sales = dow_sales.max()
print(f"\nBest day: {best_day} (${best_sales:.2f})")
```

---

### Exercise 10: Complete Analysis
**🎯 Objective**: Perform comprehensive EDA

**📝 Task**:
Create a complete analysis report including:
1. Data overview (shape, types, missing values)
2. Statistical summary
3. Top 3 products by revenue
4. Sales by region
5. Customer analysis (if merged with customer data)
6. Visualizations (histogram, bar chart, line chart)

**✅ Solution**:
```python
import matplotlib.pyplot as plt

print("="*60)
print("COMPLETE EDA REPORT")
print("="*60)

# 1. Data Overview
print("\n1. DATA OVERVIEW")
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(f"\nData Types:\n{df.dtypes}")
print(f"\nMissing Values:\n{df.isnull().sum()}")

# 2. Statistical Summary
print("\n2. STATISTICAL SUMMARY")
print(df.describe())

# 3. Top 3 products by revenue
print("\n3. TOP 3 PRODUCTS BY REVENUE")
df['Revenue'] = df['Quantity'] * df['Price']
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(3)
print(top_products)

# 4. Sales by region
print("\n4. SALES BY REGION")
region_sales = df.groupby('Region')['Revenue'].sum()
print(region_sales)

# 5. Customer analysis
print("\n5. CUSTOMER ANALYSIS")
customer_stats = df.groupby('CustomerName').agg({
    'OrderID': 'count',
    'Revenue': 'sum'
}).rename(columns={'OrderID': 'OrderCount', 'Revenue': 'TotalSpent'})
print(customer_stats.sort_values('TotalSpent', ascending=False))

# 6. Visualizations
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# Histogram
axes[0, 0].hist(df['Quantity'], bins=5, edgecolor='black')
axes[0, 0].set_title('Distribution of Quantities')
axes[0, 0].set_xlabel('Quantity')
axes[0, 0].set_ylabel('Frequency')

# Bar chart - Sales by Product
top_products.plot(kind='bar', ax=axes[0, 1], color='steelblue')
axes[0, 1].set_title('Revenue by Product')
axes[0, 1].set_xlabel('Product')
axes[0, 1].set_ylabel('Revenue ($)')
axes[0, 1].tick_params(axis='x', rotation=45)

# Bar chart - Sales by Region
region_sales.plot(kind='bar', ax=axes[1, 0], color='coral')
axes[1, 0].set_title('Revenue by Region')
axes[1, 0].set_xlabel('Region')
axes[1, 0].set_ylabel('Revenue ($)')
axes[1, 0].tick_params(axis='x', rotation=45)

# Line chart - Daily sales
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
daily_sales = df.groupby('OrderDate')['Revenue'].sum()
axes[1, 1].plot(daily_sales.index, daily_sales.values, marker='o')
axes[1, 1].set_title('Daily Sales Trend')
axes[1, 1].set_xlabel('Date')
axes[1, 1].set_ylabel('Revenue ($)')
axes[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('complete_analysis.png', dpi=300, bbox_inches='tight')
print("\n6. VISUALIZATIONS")
print("✅ Saved: complete_analysis.png")

print("\n" + "="*60)
print("REPORT COMPLETE")
print("="*60)
```

---

## 🎓 Challenge Projects

### Challenge 1: Sales Dashboard
Create a complete sales dashboard with:
- Total revenue, average order value, total orders
- Top 5 customers by spending
- Product performance comparison
- Regional sales map
- Monthly trend analysis

### Challenge 2: Customer Segmentation
Analyze customer behavior:
- Segment customers by purchase frequency
- Identify high-value customers
- Calculate customer lifetime value
- Recommend products based on purchase history

### Challenge 3: Inventory Analysis
Perform inventory analysis:
- Calculate stock turnover rate
- Identify slow-moving products
- Forecast demand for next month
- Optimize reorder points

---

## 📊 Self-Assessment Checklist

After completing exercises, check if you can:

**Beginner Level:**
- [ ] Load data from CSV/Excel
- [ ] Display and inspect data
- [ ] Check data types and shape
- [ ] Calculate basic statistics
- [ ] Filter data with conditions

**Intermediate Level:**
- [ ] Handle missing values
- [ ] Create calculated columns
- [ ] Use apply() with lambda functions
- [ ] Perform groupby aggregations
- [ ] Rename and drop columns

**Advanced Level:**
- [ ] Create pivot tables
- [ ] Merge multiple dataframes
- [ ] Work with datetime data
- [ ] Perform complex aggregations
- [ ] Create comprehensive visualizations

---

## 💡 Tips for Practice

1. **Start Simple**: Begin with beginner exercises
2. **Try First**: Attempt before looking at solutions
3. **Experiment**: Modify exercises with your own ideas
4. **Use Real Data**: Apply to your own datasets
5. **Build Projects**: Combine concepts in larger projects
6. **Review Regularly**: Practice makes perfect!

---

**Keep practicing and you'll master EDA in no time! 🚀**
