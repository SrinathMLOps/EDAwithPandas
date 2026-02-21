"""
Exploratory Data Analysis (EDA) with Pandas - Complete Guide
============================================================
This guide demonstrates all EDA concepts with real data examples,
showing before/after transformations with detailed explanations.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set display options for better visibility
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

print("="*80)
print("EXPLORATORY DATA ANALYSIS (EDA) WITH PANDAS - COMPLETE GUIDE")
print("="*80)

# ============================================================================
# 1. DATA LOADING
# ============================================================================
print("\n" + "="*80)
print("1. DATA LOADING")
print("="*80)

# Create sample dataset for demonstration
print("\n📊 Creating Sample E-commerce Dataset...")
sample_data = {
    'OrderID': [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010],
    'CustomerName': ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Brown', 'Charlie Wilson',
                     'Diana Lee', 'Eve Davis', 'Frank Miller', 'Grace Taylor', 'Henry Anderson'],
    'Product': ['Laptop', 'Phone', 'Tablet', 'Laptop', 'Phone', 
                'Headphones', 'Laptop', 'Tablet', 'Phone', 'Headphones'],
    'Quantity': [1, 2, 1, 1, 3, 2, 1, 2, 1, 4],
    'Price': [1200.00, 800.00, 500.00, 1200.00, 800.00, 
              150.00, 1200.00, 500.00, 800.00, 150.00],
    'OrderDate': ['2024-01-15', '2024-01-16', '2024-01-17', '2024-01-18', '2024-01-19',
                  '2024-01-20', '2024-01-21', '2024-01-22', '2024-01-23', '2024-01-24'],
    'Region': ['North', 'South', 'East', 'West', 'North', 
               'South', 'East', 'West', 'North', 'South'],
    'Status': ['Delivered', 'Shipped', 'Delivered', 'Processing', 'Delivered',
               'Shipped', 'Delivered', 'Processing', 'Delivered', 'Shipped']
}

# Save to CSV for demonstration
df_original = pd.DataFrame(sample_data)
df_original.to_csv('sample_orders.csv', index=False)

print("\n✅ Method 1: Read CSV File")
print("Code: df = pd.read_csv('sample_orders.csv')")
df = pd.read_csv('sample_orders.csv')
print("\n📋 RESULT - DataFrame loaded from CSV:")
print(df)
print(f"\n💡 Data Shape: {df.shape[0]} rows × {df.shape[1]} columns")

# Save to Excel for demonstration
df_original.to_excel('sample_orders.xlsx', index=False, engine='openpyxl')
print("\n✅ Method 2: Read Excel File")
print("Code: df = pd.read_excel('sample_orders.xlsx')")
df_excel = pd.read_excel('sample_orders.xlsx', engine='openpyxl')
print("\n📋 RESULT - DataFrame loaded from Excel:")
print(df_excel.head(3))

print("\n" + "-"*80)
print("🔍 CONCEPT EXPLANATION: Data Loading")
print("-"*80)
print("""
Data loading is the first step in EDA where we import data from various sources.

KEY POINTS:
• CSV files: Comma-separated values, most common format
• Excel files: Supports multiple sheets and formatting
• SQL databases: Direct connection to databases for large datasets
• pd.read_csv() returns a DataFrame object
• DataFrame is a 2D labeled data structure (like a table)

BEFORE: Data exists in external file (CSV/Excel/Database)
AFTER: Data is loaded into memory as a Pandas DataFrame ready for analysis
""")

# ============================================================================
# 2. BASIC DATA INSPECTION
# ============================================================================
print("\n" + "="*80)
print("2. BASIC DATA INSPECTION")
print("="*80)

print("\n✅ Method 1: Display Top Rows")
print("Code: df.head()")
print("\n📋 RESULT - First 5 rows:")
print(df.head())
print("\n💡 Use head(n) to see first n rows. Default is 5.")

print("\n✅ Method 2: Display Bottom Rows")
print("Code: df.tail(3)")
print("\n📋 RESULT - Last 3 rows:")
print(df.tail(3))

print("\n✅ Method 3: Display Data Types")
print("Code: df.dtypes")
print("\n📋 RESULT - Column data types:")
print(df.dtypes)

print("\n✅ Method 4: Summary Statistics")
print("Code: df.describe()")
print("\n📋 RESULT - Statistical summary:")
print(df.describe())

print("\n✅ Method 5: DataFrame Info")
print("Code: df.info()")
print("\n📋 RESULT - DataFrame information:")
df.info()

print("\n" + "-"*80)
print("🔍 CONCEPT EXPLANATION: Data Inspection")
print("-"*80)
print("""
Data inspection helps understand the structure and content of your dataset.

KEY METHODS:
• head(): Quick preview of first rows
• tail(): Check last rows for completeness
• dtypes: Identify data types (int64, float64, object, datetime)
• describe(): Statistical summary (count, mean, std, min, max, quartiles)
• info(): Memory usage, non-null counts, data types

BEFORE: Unknown data structure and content
AFTER: Clear understanding of columns, types, and basic statistics
""")

# ============================================================================
# 3. DATA CLEANING
# ============================================================================
print("\n" + "="*80)
print("3. DATA CLEANING")
print("="*80)

# Create a dirty dataset with missing values
print("\n📊 Creating Dataset with Missing Values...")
dirty_data = df.copy()
dirty_data.loc[2, 'Quantity'] = np.nan
dirty_data.loc[5, 'Price'] = np.nan
dirty_data.loc[7, 'CustomerName'] = np.nan
dirty_data.loc[8, 'Region'] = np.nan

print("\n🔴 BEFORE CLEANING:")
print(dirty_data)

print("\n✅ Method 1: Check for Missing Values")
print("Code: df.isnull().sum()")
print("\n📋 RESULT - Missing value count per column:")
print(dirty_data.isnull().sum())

print("\n✅ Method 2: Fill Missing Values")
print("Code: df.fillna(value)")
print("\n📋 Filling Quantity with 0 and Price with mean:")
df_filled = dirty_data.copy()
df_filled['Quantity'].fillna(0, inplace=True)
df_filled['Price'].fillna(df_filled['Price'].mean(), inplace=True)
df_filled['CustomerName'].fillna('Unknown', inplace=True)
df_filled['Region'].fillna('Unknown', inplace=True)

print("\n🟢 AFTER FILLING:")
print(df_filled)
print("\n📊 Missing values after filling:")
print(df_filled.isnull().sum())

print("\n✅ Method 3: Drop Missing Values")
print("Code: df.dropna()")
df_dropped = dirty_data.dropna()
print(f"\n📋 RESULT - Rows before: {len(dirty_data)}, Rows after: {len(df_dropped)}")
print(df_dropped)

print("\n✅ Method 4: Rename Columns")
print("Code: df.rename(columns={'old_name': 'new_name'})")
df_renamed = df.copy()
df_renamed.rename(columns={'OrderID': 'Order_ID', 'CustomerName': 'Customer_Name'}, inplace=True)
print("\n📋 RESULT - Column names changed:")
print(df_renamed.columns.tolist())

print("\n✅ Method 5: Drop Columns")
print("Code: df.drop(columns=['column_name'])")
df_dropped_col = df.copy()
df_dropped_col = df_dropped_col.drop(columns=['Status'])
print("\n📋 RESULT - Columns after dropping 'Status':")
print(df_dropped_col.columns.tolist())

print("\n" + "-"*80)
print("🔍 CONCEPT EXPLANATION: Data Cleaning")
print("-"*80)
print("""
Data cleaning prepares raw data for analysis by handling inconsistencies.

KEY OPERATIONS:
• isnull().sum(): Identifies missing values per column
• fillna(): Replaces missing values with specified value/strategy
  - Use mean/median for numerical columns
  - Use mode or 'Unknown' for categorical columns
• dropna(): Removes rows/columns with missing values
• rename(): Changes column names for clarity
• drop(): Removes unwanted columns

BEFORE: Dirty data with missing values, unclear names
AFTER: Clean data ready for analysis with consistent structure

⚠️ IMPORTANT: Always keep a copy of original data before cleaning!
""")


# ============================================================================
# 4. DATA TRANSFORMATION
# ============================================================================
print("\n" + "="*80)
print("4. DATA TRANSFORMATION")
print("="*80)

# Use clean data for transformations
df_clean = df.copy()
df_clean['TotalAmount'] = df_clean['Quantity'] * df_clean['Price']

print("\n🔴 BEFORE TRANSFORMATION:")
print(df_clean)

print("\n✅ Method 1: Apply Function")
print("Code: df['column'].apply(lambda x: function(x))")
print("\n📋 Creating discount column (10% off if quantity > 1):")
df_clean['Discount'] = df_clean['Quantity'].apply(lambda x: 0.10 if x > 1 else 0)
df_clean['FinalAmount'] = df_clean['TotalAmount'] * (1 - df_clean['Discount'])

print("\n🟢 AFTER APPLYING FUNCTION:")
print(df_clean[['OrderID', 'Quantity', 'TotalAmount', 'Discount', 'FinalAmount']])

print("\n✅ Method 2: Group By and Aggregate")
print("Code: df.groupby('column').agg({'column': 'sum'})")
print("\n📋 Total sales by Product:")
product_sales = df_clean.groupby('Product').agg({
    'Quantity': 'sum',
    'TotalAmount': 'sum',
    'OrderID': 'count'
}).rename(columns={'OrderID': 'OrderCount'})

print("\n🟢 RESULT - Aggregated by Product:")
print(product_sales)

print("\n📋 Sales by Region:")
region_sales = df_clean.groupby('Region').agg({
    'TotalAmount': ['sum', 'mean', 'count']
})
print("\n🟢 RESULT - Aggregated by Region:")
print(region_sales)

print("\n✅ Method 3: Pivot Tables")
print("Code: df.pivot_table(index='col1', values='col2', aggfunc='mean')")
pivot = df_clean.pivot_table(
    index='Product', 
    columns='Region', 
    values='TotalAmount', 
    aggfunc='sum',
    fill_value=0
)
print("\n🟢 RESULT - Pivot Table (Product vs Region):")
print(pivot)

print("\n✅ Method 4: Merge DataFrames")
print("Code: pd.merge(df1, df2, on='column')")

# Create customer info dataframe
customer_info = pd.DataFrame({
    'CustomerName': ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Brown', 'Charlie Wilson'],
    'Email': ['john@email.com', 'jane@email.com', 'bob@email.com', 'alice@email.com', 'charlie@email.com'],
    'MembershipLevel': ['Gold', 'Silver', 'Bronze', 'Gold', 'Silver']
})

print("\n📋 Customer Info DataFrame:")
print(customer_info)

merged_df = pd.merge(df_clean, customer_info, on='CustomerName', how='left')
print("\n🟢 RESULT - Merged DataFrame:")
print(merged_df[['OrderID', 'CustomerName', 'Email', 'MembershipLevel', 'TotalAmount']].head())

print("\n✅ Method 5: Concatenate DataFrames")
print("Code: pd.concat([df1, df2])")

# Create additional orders
new_orders = pd.DataFrame({
    'OrderID': [1011, 1012],
    'CustomerName': ['Ivy Clark', 'Jack White'],
    'Product': ['Laptop', 'Phone'],
    'Quantity': [1, 2],
    'Price': [1200.00, 800.00],
    'OrderDate': ['2024-01-25', '2024-01-26'],
    'Region': ['East', 'West'],
    'Status': ['Processing', 'Shipped']
})

print("\n📋 New Orders:")
print(new_orders)

concatenated_df = pd.concat([df, new_orders], ignore_index=True)
print(f"\n🟢 RESULT - Concatenated DataFrame (rows: {len(df)} + {len(new_orders)} = {len(concatenated_df)}):")
print(concatenated_df.tail())

print("\n" + "-"*80)
print("🔍 CONCEPT EXPLANATION: Data Transformation")
print("-"*80)
print("""
Data transformation reshapes and enriches data for deeper analysis.

KEY OPERATIONS:

1. APPLY FUNCTION:
   • Applies custom logic to each row/column
   • Lambda functions for quick transformations
   • BEFORE: Raw values
   • AFTER: Calculated/transformed values

2. GROUP BY & AGGREGATE:
   • Groups data by categories
   • Applies aggregation functions (sum, mean, count, etc.)
   • BEFORE: Individual transactions
   • AFTER: Summarized insights by groups

3. PIVOT TABLES:
   • Reshapes data for cross-tabulation
   • Creates matrix view of relationships
   • BEFORE: Long format data
   • AFTER: Wide format with multi-dimensional view

4. MERGE:
   • Combines dataframes based on common columns
   • Types: inner, left, right, outer
   • BEFORE: Separate datasets
   • AFTER: Enriched dataset with combined information

5. CONCATENATE:
   • Stacks dataframes vertically (rows) or horizontally (columns)
   • BEFORE: Multiple separate datasets
   • AFTER: Single unified dataset

💡 TIP: Choose transformation based on your analysis goal!
""")

# ============================================================================
# 5. DATA VISUALIZATION INTEGRATION
# ============================================================================
print("\n" + "="*80)
print("5. DATA VISUALIZATION INTEGRATION")
print("="*80)

print("\n✅ Method 1: Histogram")
print("Code: df['column'].hist()")
print("\n📊 Creating histogram for Quantity distribution...")

plt.figure(figsize=(10, 6))
df_clean['Quantity'].hist(bins=5, edgecolor='black', alpha=0.7)
plt.title('Distribution of Order Quantities', fontsize=14, fontweight='bold')
plt.xlabel('Quantity')
plt.ylabel('Frequency')
plt.grid(axis='y', alpha=0.3)
plt.savefig('histogram_quantity.png', dpi=300, bbox_inches='tight')
print("✅ Saved: histogram_quantity.png")

print("\n✅ Method 2: Boxplot")
print("Code: df.boxplot(column='column1', by='column2')")
print("\n📊 Creating boxplot for Price by Product...")

plt.figure(figsize=(10, 6))
df_clean.boxplot(column='Price', by='Product', grid=False)
plt.title('Price Distribution by Product', fontsize=14, fontweight='bold')
plt.suptitle('')  # Remove default title
plt.xlabel('Product')
plt.ylabel('Price ($)')
plt.savefig('boxplot_price.png', dpi=300, bbox_inches='tight')
print("✅ Saved: boxplot_price.png")

print("\n✅ Method 3: Bar Chart")
print("Code: df.groupby('column').sum().plot(kind='bar')")
print("\n📊 Creating bar chart for Total Sales by Product...")

plt.figure(figsize=(10, 6))
product_sales['TotalAmount'].plot(kind='bar', color='steelblue', edgecolor='black')
plt.title('Total Sales by Product', fontsize=14, fontweight='bold')
plt.xlabel('Product')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('barchart_sales.png', dpi=300, bbox_inches='tight')
print("✅ Saved: barchart_sales.png")

print("\n✅ Method 4: Line Chart")
print("Code: df.plot(x='column1', y='column2', kind='line')")
print("\n📊 Creating line chart for Sales Trend...")

df_clean['OrderDate'] = pd.to_datetime(df_clean['OrderDate'])
daily_sales = df_clean.groupby('OrderDate')['TotalAmount'].sum().reset_index()

plt.figure(figsize=(12, 6))
plt.plot(daily_sales['OrderDate'], daily_sales['TotalAmount'], marker='o', linewidth=2, markersize=8)
plt.title('Daily Sales Trend', fontsize=14, fontweight='bold')
plt.xlabel('Date')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('linechart_trend.png', dpi=300, bbox_inches='tight')
print("✅ Saved: linechart_trend.png")

print("\n" + "-"*80)
print("🔍 CONCEPT EXPLANATION: Data Visualization")
print("-"*80)
print("""
Visualization makes patterns and insights immediately visible.

KEY CHART TYPES:

1. HISTOGRAM:
   • Shows distribution of numerical data
   • BEFORE: Raw numbers
   • AFTER: Visual pattern of frequency distribution
   • USE: Understand data spread, identify outliers

2. BOXPLOT:
   • Displays quartiles, median, and outliers
   • BEFORE: List of values
   • AFTER: Visual summary of distribution
   • USE: Compare distributions across categories

3. BAR CHART:
   • Compares categorical data
   • BEFORE: Aggregated numbers
   • AFTER: Visual comparison of magnitudes
   • USE: Compare totals across categories

4. LINE CHART:
   • Shows trends over time
   • BEFORE: Time-series data points
   • AFTER: Visual trend pattern
   • USE: Identify trends, seasonality, patterns

💡 TIP: Choose chart type based on data type and question!
""")

print("\n" + "="*80)
print("📚 SUMMARY OF DATA TRANSFORMATIONS")
print("="*80)
print(f"""
Original Dataset: {df.shape[0]} rows × {df.shape[1]} columns
After Cleaning: Handled missing values
After Transformation: Added calculated columns (TotalAmount, Discount, FinalAmount)
After Aggregation: Created summary views by Product and Region
After Merge: Enriched with customer information
After Concatenation: Extended with new orders

Total Visualizations Created: 4 charts saved as PNG files
""")

print("\n✅ Script completed successfully!")
print("="*80)
