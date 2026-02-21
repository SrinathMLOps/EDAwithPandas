# 📊 Exploratory Data Analysis (EDA) with Pandas - Complete Guide

## 🎯 Table of Contents
1. [Data Loading](#1-data-loading)
2. [Basic Data Inspection](#2-basic-data-inspection)
3. [Data Cleaning](#3-data-cleaning)
4. [Data Transformation](#4-data-transformation)
5. [Data Visualization](#5-data-visualization)
6. [Complete Workflow Diagram](#complete-workflow-diagram)
7. [Quick Reference Cheat Sheet](#quick-reference-cheat-sheet)

---

## 1. Data Loading

### 🎓 Concept
Data loading is the process of importing data from external sources into a Pandas DataFrame for analysis.

### 📝 Methods

#### Method 1: Read CSV File
```python
df = pd.read_csv('filename.csv')
```

**BEFORE:**
```
📄 filename.csv (External File)
OrderID,CustomerName,Product,Price
1001,John Doe,Laptop,1200.00
1002,Jane Smith,Phone,800.00
```

**AFTER:**
```
📊 DataFrame in Memory
   OrderID CustomerName Product   Price
0     1001     John Doe  Laptop  1200.0
1     1002   Jane Smith   Phone   800.0
```

**💡 Key Points:**
- CSV = Comma Separated Values
- Most common data format
- Lightweight and universal
- Can specify delimiter, encoding, etc.

#### Method 2: Read Excel File
```python
df = pd.read_excel('filename.xlsx')
```

**BEFORE:**
```
📗 filename.xlsx (Excel Workbook)
Multiple sheets, formatting, formulas
```

**AFTER:**
```
📊 DataFrame (Single Sheet Data)
Clean tabular structure without formatting
```

**💡 Key Points:**
- Supports .xlsx and .xls formats
- Can read specific sheets: `sheet_name='Sheet1'`
- Requires openpyxl or xlrd library
- Slower than CSV for large files

#### Method 3: Read from SQL Database
```python
import sqlite3
conn = sqlite3.connect('database.db')
df = pd.read_sql(query, connection)
```

**BEFORE:**
```
🗄️ SQL Database
Tables with relationships, indexes, constraints
```

**AFTER:**
```
📊 DataFrame (Query Result)
Flattened table structure ready for analysis
```

**💡 Key Points:**
- Direct connection to databases
- Efficient for large datasets
- Can use SQL queries for filtering
- Supports MySQL, PostgreSQL, SQLite, etc.

### 🔄 Data Flow Diagram
```
┌─────────────────┐
│  External Data  │
│  (CSV/Excel/DB) │
└────────┬────────┘
         │
         │ pd.read_csv()
         │ pd.read_excel()
         │ pd.read_sql()
         ▼
┌─────────────────┐
│   DataFrame     │
│  (In Memory)    │
│                 │
│  Rows × Columns │
└─────────────────┘
```

---

## 2. Basic Data Inspection

### 🎓 Concept
Data inspection helps you understand the structure, content, and quality of your dataset before analysis.

### 📝 Methods

#### Method 1: Display Top Rows
```python
df.head()      # First 5 rows (default)
df.head(10)    # First 10 rows
```

**BEFORE:** Unknown data content

**AFTER:** 
```
   OrderID CustomerName Product   Price
0     1001     John Doe  Laptop  1200.0
1     1002   Jane Smith   Phone   800.0
2     1003  Bob Johnson  Tablet   500.0
3     1004  Alice Brown  Laptop  1200.0
4     1005 Charlie Wilson Phone   800.0
```

**💡 Use Case:** Quick preview to understand data structure

#### Method 2: Display Bottom Rows
```python
df.tail()      # Last 5 rows
df.tail(3)     # Last 3 rows
```

**💡 Use Case:** Check if data loaded completely, verify last entries

#### Method 3: Display Data Types
```python
df.dtypes
```

**RESULT:**
```
OrderID           int64
CustomerName     object
Product          object
Quantity          int64
Price           float64
OrderDate        object
Region           object
Status           object
```

**💡 Key Points:**
- `int64`: Integer numbers
- `float64`: Decimal numbers
- `object`: Text/strings
- `datetime64`: Date and time
- `bool`: True/False values

#### Method 4: Summary Statistics
```python
df.describe()
```

**RESULT:**
```
         OrderID    Quantity        Price
count      10.00       10.00        10.00
mean     1005.50        1.80       710.00
std         3.03        0.92       408.66
min      1001.00        1.00       150.00
25%      1003.25        1.00       500.00
50%      1005.50        1.50       800.00
75%      1007.75        2.00      1200.00
max      1010.00        4.00      1200.00
```

**💡 Key Metrics:**
- `count`: Number of non-null values
- `mean`: Average value
- `std`: Standard deviation (spread)
- `min/max`: Range of values
- `25%/50%/75%`: Quartiles

#### Method 5: DataFrame Info
```python
df.info()
```

**RESULT:**
```
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 10 entries, 0 to 9
Data columns (total 8 columns):
 #   Column        Non-Null Count  Dtype  
---  ------        --------------  -----  
 0   OrderID       10 non-null     int64  
 1   CustomerName  10 non-null     object 
 2   Product       10 non-null     object 
 3   Quantity      10 non-null     int64  
 4   Price         10 non-null     float64
 5   OrderDate     10 non-null     object 
 6   Region        10 non-null     object 
 7   Status        10 non-null     object 
dtypes: float64(1), int64(2), object(5)
memory usage: 768.0+ bytes
```

**💡 Key Information:**
- Total rows and columns
- Non-null counts (missing data detection)
- Data types per column
- Memory usage

### 🔄 Inspection Flow
```
┌──────────────┐
│  DataFrame   │
└──────┬───────┘
       │
       ├─► head()     → Preview first rows
       ├─► tail()     → Preview last rows
       ├─► dtypes     → Check data types
       ├─► describe() → Statistical summary
       └─► info()     → Structure & memory
```

---

## 3. Data Cleaning

### 🎓 Concept
Data cleaning removes or fixes errors, inconsistencies, and missing values to prepare data for analysis.

### 📝 Methods

#### Method 1: Check for Missing Values
```python
df.isnull().sum()
```

**BEFORE (Dirty Data):**
```
   OrderID CustomerName Product  Quantity  Price
0     1001     John Doe  Laptop       1.0  1200.0
1     1002   Jane Smith   Phone       2.0   800.0
2     1003  Bob Johnson  Tablet       NaN   500.0  ← Missing
3     1004  Alice Brown  Laptop       1.0  1200.0
4     1005 Charlie Wilson Phone       3.0   800.0
5     1006     Diana Lee Headphones   2.0    NaN  ← Missing
6     1007    Eve Davis  Laptop       1.0  1200.0
7     1008          NaN  Tablet       2.0   500.0  ← Missing
8     1009  Grace Taylor   Phone       1.0   800.0
```

**RESULT:**
```
OrderID         0
CustomerName    1
Product         0
Quantity        1
Price           1
dtype: int64
```

**💡 Interpretation:** 
- 0 = No missing values
- 1+ = Number of missing values in that column

#### Method 2: Fill Missing Values
```python
# Fill with specific value
df['Quantity'].fillna(0, inplace=True)

# Fill with mean
df['Price'].fillna(df['Price'].mean(), inplace=True)

# Fill with forward fill (previous value)
df['Region'].fillna(method='ffill', inplace=True)

# Fill with backward fill (next value)
df['Region'].fillna(method='bfill', inplace=True)
```

**AFTER FILLING:**
```
   OrderID CustomerName Product  Quantity    Price
0     1001     John Doe  Laptop       1.0  1200.00
1     1002   Jane Smith   Phone       2.0   800.00
2     1003  Bob Johnson  Tablet       0.0   500.00  ← Filled with 0
3     1004  Alice Brown  Laptop       1.0  1200.00
4     1005 Charlie Wilson Phone       3.0   800.00
5     1006     Diana Lee Headphones   2.0   710.00  ← Filled with mean
6     1007    Eve Davis  Laptop       1.0  1200.00
7     1008      Unknown  Tablet       2.0   500.00  ← Filled with 'Unknown'
8     1009  Grace Taylor   Phone       1.0   800.00
```

**💡 Strategies:**
- Numerical: Use mean, median, or 0
- Categorical: Use mode or 'Unknown'
- Time series: Use forward/backward fill

#### Method 3: Drop Missing Values
```python
# Drop rows with any missing value
df.dropna()

# Drop rows where specific column is missing
df.dropna(subset=['Price'])

# Drop columns with missing values
df.dropna(axis=1)
```

**BEFORE:** 10 rows with 3 missing values

**AFTER:** 7 rows (removed 3 rows with missing data)

**⚠️ Warning:** Dropping data reduces dataset size. Use carefully!

#### Method 4: Rename Columns
```python
df.rename(columns={'OrderID': 'Order_ID', 
                   'CustomerName': 'Customer_Name'}, 
          inplace=True)
```

**BEFORE:**
```
Columns: ['OrderID', 'CustomerName', 'Product']
```

**AFTER:**
```
Columns: ['Order_ID', 'Customer_Name', 'Product']
```

**💡 Use Case:** 
- Make names more readable
- Follow naming conventions
- Fix typos or inconsistencies

#### Method 5: Drop Columns
```python
df.drop(columns=['Status'], inplace=True)
```

**BEFORE:** 8 columns

**AFTER:** 7 columns (removed 'Status')

**💡 Use Case:** Remove irrelevant or redundant columns

### 🔄 Cleaning Flow Diagram
```
┌─────────────────┐
│   Dirty Data    │
│  (Missing, etc) │
└────────┬────────┘
         │
         ├─► isnull()  → Identify missing
         │
         ├─► fillna()  → Fill missing values
         │      OR
         ├─► dropna()  → Remove missing rows
         │
         ├─► rename()  → Fix column names
         │
         └─► drop()    → Remove columns
         │
         ▼
┌─────────────────┐
│   Clean Data    │
│ (Ready for use) │
└─────────────────┘
```

### 📊 Before vs After Comparison
```
BEFORE CLEANING:
- 10 rows
- 3 missing values
- Inconsistent column names
- Unnecessary columns

AFTER CLEANING:
- 10 rows (if filled) or 7 rows (if dropped)
- 0 missing values
- Clear, consistent column names
- Only relevant columns
```

---

## 4. Data Transformation

### 🎓 Concept
Data transformation reshapes, enriches, and aggregates data to extract meaningful insights.

### 📝 Methods

#### Method 1: Apply Function
```python
# Using lambda function
df['Discount'] = df['Quantity'].apply(lambda x: 0.10 if x > 1 else 0)

# Using custom function
def calculate_discount(quantity):
    if quantity > 2:
        return 0.15
    elif quantity > 1:
        return 0.10
    else:
        return 0
        
df['Discount'] = df['Quantity'].apply(calculate_discount)
```

**BEFORE:**
```
   OrderID  Quantity  Price
0     1001         1  1200.0
1     1002         2   800.0
2     1003         1   500.0
3     1004         3   800.0
```

**AFTER:**
```
   OrderID  Quantity  Price  Discount  FinalAmount
0     1001         1  1200.0      0.00      1200.00
1     1002         2   800.0      0.10      1440.00  ← 10% discount
2     1003         1   500.0      0.00       500.00
3     1004         3   800.0      0.15      2040.00  ← 15% discount
```

**💡 Key Points:**
- Apply custom logic to each row
- Lambda for simple operations
- Custom functions for complex logic
- Creates new calculated columns

#### Method 2: Group By and Aggregate
```python
# Single aggregation
df.groupby('Product')['Quantity'].sum()

# Multiple aggregations
df.groupby('Product').agg({
    'Quantity': 'sum',
    'Price': 'mean',
    'OrderID': 'count'
})
```

**BEFORE (Individual Transactions):**
```
   OrderID Product  Quantity  Price
0     1001  Laptop         1  1200.0
1     1002   Phone         2   800.0
2     1003  Tablet         1   500.0
3     1004  Laptop         1  1200.0
4     1005   Phone         3   800.0
5     1006 Headphones      2   150.0
6     1007  Laptop         1  1200.0
7     1008  Tablet         2   500.0
8     1009   Phone         1   800.0
9     1010 Headphones      4   150.0
```

**AFTER (Aggregated by Product):**
```
Product      Quantity_Sum  Price_Mean  Order_Count
Headphones              6       150.0            2
Laptop                  3      1200.0            3
Phone                   6       800.0            3
Tablet                  3       500.0            2
```

**💡 Common Aggregations:**
- `sum()`: Total
- `mean()`: Average
- `count()`: Number of records
- `min()/max()`: Range
- `std()`: Standard deviation

#### Method 3: Pivot Tables
```python
pivot = df.pivot_table(
    index='Product',
    columns='Region', 
    values='Price',
    aggfunc='sum',
    fill_value=0
)
```

**BEFORE (Long Format):**
```
   Product  Region  Price
0   Laptop   North  1200.0
1    Phone   South   800.0
2   Tablet    East   500.0
3   Laptop    West  1200.0
4    Phone   North   800.0
```

**AFTER (Wide Format - Pivot Table):**
```
Region      East   North   South    West
Product                                 
Headphones     0       0   300.0       0
Laptop     1200.0  1200.0       0  1200.0
Phone          0  1600.0   800.0       0
Tablet      500.0       0       0   500.0
```

**💡 Use Cases:**
- Cross-tabulation analysis
- Multi-dimensional summaries
- Excel-like pivot table functionality
- Easy comparison across categories

#### Method 4: Merge DataFrames
```python
# Inner merge (only matching records)
pd.merge(df1, df2, on='CustomerName', how='inner')

# Left merge (all from left, matching from right)
pd.merge(df1, df2, on='CustomerName', how='left')

# Right merge (all from right, matching from left)
pd.merge(df1, df2, on='CustomerName', how='right')

# Outer merge (all records from both)
pd.merge(df1, df2, on='CustomerName', how='outer')
```

**BEFORE (Two Separate DataFrames):**

DataFrame 1 (Orders):
```
   OrderID CustomerName Product  Price
0     1001     John Doe  Laptop  1200.0
1     1002   Jane Smith   Phone   800.0
2     1003  Bob Johnson  Tablet   500.0
```

DataFrame 2 (Customer Info):
```
   CustomerName           Email MembershipLevel
0      John Doe  john@email.com            Gold
1    Jane Smith  jane@email.com          Silver
2   Bob Johnson   bob@email.com          Bronze
```

**AFTER (Merged DataFrame):**
```
   OrderID CustomerName Product  Price           Email MembershipLevel
0     1001     John Doe  Laptop  1200.0  john@email.com            Gold
1     1002   Jane Smith   Phone   800.0  jane@email.com          Silver
2     1003  Bob Johnson  Tablet   500.0   bob@email.com          Bronze
```

**💡 Merge Types:**
```
INNER:  Only matching records from both
LEFT:   All from left + matching from right
RIGHT:  All from right + matching from left
OUTER:  All records from both (with NaN for non-matches)
```

#### Method 5: Concatenate DataFrames
```python
# Vertical concatenation (stack rows)
pd.concat([df1, df2], ignore_index=True)

# Horizontal concatenation (add columns)
pd.concat([df1, df2], axis=1)
```

**BEFORE (Two Separate DataFrames):**

DataFrame 1 (January Orders):
```
   OrderID CustomerName Product
0     1001     John Doe  Laptop
1     1002   Jane Smith   Phone
```

DataFrame 2 (February Orders):
```
   OrderID CustomerName Product
0     2001    Alice Lee  Tablet
1     2002     Bob Chen   Phone
```

**AFTER (Concatenated):**
```
   OrderID CustomerName Product
0     1001     John Doe  Laptop
1     1002   Jane Smith   Phone
2     2001    Alice Lee  Tablet
3     2002     Bob Chen   Phone
```

**💡 Use Cases:**
- Combine data from multiple time periods
- Stack similar datasets
- Add new columns from different sources

### 🔄 Transformation Flow Diagram
```
┌──────────────────┐
│   Raw Data       │
└────────┬─────────┘
         │
         ├─► apply()      → Calculate new columns
         │
         ├─► groupby()    → Aggregate by categories
         │
         ├─► pivot_table()→ Reshape for analysis
         │
         ├─► merge()      → Combine with other data
         │
         └─► concat()     → Stack datasets
         │
         ▼
┌──────────────────┐
│ Transformed Data │
│ (Analysis-Ready) │
└──────────────────┘
```

---

## 5. Data Visualization

### 🎓 Concept
Visualization converts numbers into visual patterns, making insights immediately apparent.

### 📝 Chart Types

#### 1. Histogram
```python
df['Quantity'].hist(bins=10)
plt.title('Distribution of Quantities')
plt.xlabel('Quantity')
plt.ylabel('Frequency')
```

**Purpose:** Show distribution of numerical data

**BEFORE (Raw Data):**
```
Quantity: [1, 2, 1, 1, 3, 2, 1, 2, 1, 4]
```

**AFTER (Visual Pattern):**
```
Frequency
    8 |     ████
    6 |     ████
    4 |     ████  ████
    2 |     ████  ████  ████
    0 |_____|_____|_____|_____
          1     2     3     4
              Quantity
```

**💡 Insights:**
- Most orders have quantity 1
- Few orders have quantity 3-4
- Right-skewed distribution

#### 2. Boxplot
```python
df.boxplot(column='Price', by='Product')
```

**Purpose:** Compare distributions and identify outliers

**Visual Structure:**
```
        │
    Max ├─────
        │     │
     Q3 ├─────┤
        │     │  ← Box (IQR)
 Median ├─────┤
        │     │
     Q1 ├─────┤
        │     │
    Min ├─────
        │
```

**💡 Insights:**
- Median (middle line)
- Quartiles (box edges)
- Outliers (dots beyond whiskers)
- Compare across categories

#### 3. Bar Chart
```python
df.groupby('Product')['Price'].sum().plot(kind='bar')
```

**Purpose:** Compare categorical data

**BEFORE (Numbers):**
```
Product      Total_Sales
Laptop            3600.0
Phone             2400.0
Tablet            1000.0
Headphones         600.0
```

**AFTER (Visual Comparison):**
```
Sales ($)
 4000 |  ████
 3000 |  ████
 2000 |  ████  ████
 1000 |  ████  ████  ████
    0 |  ████  ████  ████  ████
      | Laptop Phone Tablet Head
```

**💡 Insights:**
- Laptops generate most revenue
- Easy visual comparison
- Clear ranking of products

#### 4. Line Chart
```python
df.plot(x='Date', y='Sales', kind='line')
```

**Purpose:** Show trends over time

**BEFORE (Time Series Data):**
```
Date        Sales
2024-01-15  1200
2024-01-16  1600
2024-01-17   500
2024-01-18  1200
2024-01-19  2400
```

**AFTER (Trend Visualization):**
```
Sales
2400 |              ●
2000 |         ●
1600 |    ●
1200 | ●        ●
 800 |
 400 |      ●
   0 |_________________
     15  16  17  18  19
          January
```

**💡 Insights:**
- Upward/downward trends
- Seasonality patterns
- Anomalies or spikes

### 🎨 Choosing the Right Chart

```
┌─────────────────────────────────────────────────┐
│ Data Type          │ Best Chart Type            │
├────────────────────┼────────────────────────────┤
│ Distribution       │ Histogram, Boxplot         │
│ Comparison         │ Bar Chart, Column Chart    │
│ Trend over time    │ Line Chart, Area Chart     │
│ Relationship       │ Scatter Plot               │
│ Composition        │ Pie Chart, Stacked Bar     │
│ Correlation        │ Heatmap, Scatter Matrix    │
└─────────────────────────────────────────────────┘
```

---

## Complete Workflow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    EDA COMPLETE WORKFLOW                     │
└─────────────────────────────────────────────────────────────┘

1. DATA LOADING
   ┌──────────┐
   │ CSV/Excel│
   │ Database │
   └────┬─────┘
        │ pd.read_csv()
        │ pd.read_excel()
        │ pd.read_sql()
        ▼
   ┌──────────┐
   │DataFrame │
   └────┬─────┘

2. DATA INSPECTION
        │
        ├─► head() / tail()
        ├─► dtypes
        ├─► describe()
        └─► info()
        │
        ▼
   ┌──────────┐
   │ Understand│
   │ Structure │
   └────┬─────┘

3. DATA CLEANING
        │
        ├─► isnull()
        ├─► fillna() / dropna()
        ├─► rename()
        └─► drop()
        │
        ▼
   ┌──────────┐
   │Clean Data│
   └────┬─────┘

4. DATA TRANSFORMATION
        │
        ├─► apply()
        ├─► groupby()
        ├─► pivot_table()
        ├─► merge()
        └─► concat()
        │
        ▼
   ┌──────────┐
   │Transformed│
   │   Data   │
   └────┬─────┘

5. DATA VISUALIZATION
        │
        ├─► hist()
        ├─► boxplot()
        ├─► plot(kind='bar')
        └─► plot(kind='line')
        │
        ▼
   ┌──────────┐
   │ Insights │
   │ & Reports│
   └──────────┘
```

---

## Quick Reference Cheat Sheet

### 🔧 Essential Commands

```python
# LOADING
df = pd.read_csv('file.csv')
df = pd.read_excel('file.xlsx')
df = pd.read_sql(query, conn)

# INSPECTION
df.head()                    # First 5 rows
df.tail()                    # Last 5 rows
df.shape                     # (rows, columns)
df.dtypes                    # Data types
df.describe()                # Statistics
df.info()                    # Structure info

# CLEANING
df.isnull().sum()            # Count missing
df.fillna(value)             # Fill missing
df.dropna()                  # Drop missing
df.rename(columns={})        # Rename columns
df.drop(columns=[])          # Drop columns

# TRANSFORMATION
df['new'] = df['col'].apply(lambda x: x*2)
df.groupby('col').agg({'col2': 'sum'})
df.pivot_table(index='col1', values='col2')
pd.merge(df1, df2, on='col')
pd.concat([df1, df2])

# VISUALIZATION
df['col'].hist()             # Histogram
df.boxplot(column='col')     # Boxplot
df.plot(kind='bar')          # Bar chart
df.plot(kind='line')         # Line chart
```

### 📊 Data Types Reference

```
int64      → Integers (1, 2, 3)
float64    → Decimals (1.5, 2.7)
object     → Text/Strings ('hello')
datetime64 → Dates (2024-01-15)
bool       → True/False
category   → Categories (Low, Medium, High)
```

### 🎯 Common Aggregations

```python
.sum()      # Total
.mean()     # Average
.median()   # Middle value
.min()      # Minimum
.max()      # Maximum
.count()    # Count non-null
.std()      # Standard deviation
.var()      # Variance
```

### 🔄 Merge Types

```
INNER  → Only matching records
LEFT   → All left + matching right
RIGHT  → All right + matching left
OUTER  → All records from both
```

---

## 💡 Best Practices

1. **Always keep a copy of original data**
   ```python
   df_original = df.copy()
   ```

2. **Check for missing values first**
   ```python
   df.isnull().sum()
   ```

3. **Understand data types before operations**
   ```python
   df.dtypes
   ```

4. **Use meaningful variable names**
   ```python
   # Good
   customer_orders = df.groupby('customer')['orders'].sum()
   
   # Bad
   x = df.groupby('customer')['orders'].sum()
   ```

5. **Document your transformations**
   ```python
   # Calculate total amount with 10% discount
   df['total'] = df['price'] * df['quantity'] * 0.9
   ```

6. **Visualize before and after transformations**
   ```python
   df['price'].hist()  # Before
   # ... transformation ...
   df['price'].hist()  # After
   ```

7. **Handle missing data appropriately**
   - Numerical: mean/median
   - Categorical: mode/'Unknown'
   - Time series: forward/backward fill

8. **Choose the right chart for your data**
   - Distribution → Histogram
   - Comparison → Bar chart
   - Trend → Line chart
   - Relationship → Scatter plot

---

## 🎓 Learning Path

```
Beginner    → Data Loading & Inspection
            → Basic Cleaning (fillna, dropna)
            → Simple Visualizations (hist, bar)

Intermediate → Advanced Cleaning (rename, drop)
            → Transformations (apply, groupby)
            → Multiple Visualizations

Advanced    → Complex Transformations (pivot, merge)
            → Custom Functions
            → Interactive Visualizations
            → Performance Optimization
```

---

## 📚 Additional Resources

- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **Matplotlib Gallery**: https://matplotlib.org/stable/gallery/
- **Seaborn Tutorial**: https://seaborn.pydata.org/tutorial.html
- **Data Cleaning Guide**: Focus on handling missing data, outliers, duplicates
- **Visualization Best Practices**: Choose appropriate charts for data types

---

**Created with ❤️ for Data Analysis Learning**
