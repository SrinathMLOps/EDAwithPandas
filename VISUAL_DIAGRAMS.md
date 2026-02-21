# 📊 EDA Visual Diagrams & Flowcharts

## 🎯 Complete EDA Process Flow

```
╔═══════════════════════════════════════════════════════════════════════════╗
║                    EXPLORATORY DATA ANALYSIS WORKFLOW                      ║
╚═══════════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────────┐
│ STEP 1: DATA LOADING                                                     │
└─────────────────────────────────────────────────────────────────────────┘

    📄 CSV File              📗 Excel File           🗄️ SQL Database
    ┌─────────┐             ┌──────────┐           ┌──────────────┐
    │ data.csv│             │ data.xlsx│           │ SELECT * FROM│
    │         │             │          │           │ table        │
    └────┬────┘             └────┬─────┘           └──────┬───────┘
         │                       │                        │
         │ pd.read_csv()         │ pd.read_excel()        │ pd.read_sql()
         │                       │                        │
         └───────────────────────┴────────────────────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │   📊 DATAFRAME         │
                    │   (In Memory)          │
                    │                        │
                    │   Rows × Columns       │
                    └────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ STEP 2: DATA INSPECTION                                                  │
└─────────────────────────────────────────────────────────────────────────┘

                    ┌────────────────────────┐
                    │   📊 DATAFRAME         │
                    └───────────┬────────────┘
                                │
                ┌───────────────┼───────────────┐
                │               │               │
                ▼               ▼               ▼
         ┌──────────┐    ┌──────────┐   ┌──────────┐
         │ df.head()│    │df.dtypes │   │df.info() │
         │          │    │          │   │          │
         │ Preview  │    │ Check    │   │ Structure│
         │ First    │    │ Data     │   │ & Memory │
         │ Rows     │    │ Types    │   │ Info     │
         └──────────┘    └──────────┘   └──────────┘
                │               │               │
                └───────────────┼───────────────┘
                                │
                                ▼
                    ┌────────────────────────┐
                    │ df.describe()          │
                    │                        │
                    │ Statistical Summary    │
                    │ • Count                │
                    │ • Mean                 │
                    │ • Std Dev              │
                    │ • Min/Max              │
                    │ • Quartiles            │
                    └────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ STEP 3: DATA CLEANING                                                    │
└─────────────────────────────────────────────────────────────────────────┘

    ┌────────────────────────────────────────────────────────┐
    │ 🔴 DIRTY DATA                                          │
    │ • Missing values (NaN)                                 │
    │ • Inconsistent names                                   │
    │ • Unnecessary columns                                  │
    │ • Duplicates                                           │
    └───────────────────────┬────────────────────────────────┘
                            │
            ┌───────────────┼───────────────┐
            │               │               │
            ▼               ▼               ▼
    ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
    │ IDENTIFY     │ │ HANDLE       │ │ RESTRUCTURE  │
    │              │ │              │ │              │
    │ isnull()     │ │ fillna()     │ │ rename()     │
    │ .sum()       │ │ dropna()     │ │ drop()       │
    └──────────────┘ └──────────────┘ └──────────────┘
            │               │               │
            └───────────────┼───────────────┘
                            │
                            ▼
    ┌────────────────────────────────────────────────────────┐
    │ 🟢 CLEAN DATA                                          │
    │ • No missing values                                    │
    │ • Consistent structure                                 │
    │ • Relevant columns only                                │
    │ • Ready for analysis                                   │
    └────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ STEP 4: DATA TRANSFORMATION                                              │
└─────────────────────────────────────────────────────────────────────────┘

    ┌────────────────────────────────────────────────────────┐
    │ CLEAN DATA                                             │
    └───────────────────────┬────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ CALCULATE    │    │ AGGREGATE    │    │ RESHAPE      │
│              │    │              │    │              │
│ apply()      │    │ groupby()    │    │ pivot_table()│
│ • New cols   │    │ • Sum        │    │ • Cross-tab  │
│ • Transform  │    │ • Mean       │    │ • Matrix     │
│ • Custom     │    │ • Count      │    │ • Wide fmt   │
└──────────────┘    └──────────────┘    └──────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ COMBINE      │    │ STACK        │    │ ENRICH       │
│              │    │              │    │              │
│ merge()      │    │ concat()     │    │ • Join       │
│ • Inner      │    │ • Vertical   │    │ • Lookup     │
│ • Left       │    │ • Horizontal │    │ • Add info   │
│ • Right      │    │ • Append     │    │              │
│ • Outer      │    │              │    │              │
└──────────────┘    └──────────────┘    └──────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
                            ▼
    ┌────────────────────────────────────────────────────────┐
    │ TRANSFORMED DATA                                       │
    │ • Calculated columns                                   │
    │ • Aggregated insights                                  │
    │ • Reshaped for analysis                                │
    │ • Combined from multiple sources                       │
    └────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│ STEP 5: DATA VISUALIZATION                                               │
└─────────────────────────────────────────────────────────────────────────┘

    ┌────────────────────────────────────────────────────────┐
    │ TRANSFORMED DATA                                       │
    └───────────────────────┬────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ DISTRIBUTION │    │ COMPARISON   │    │ TREND        │
│              │    │              │    │              │
│ Histogram    │    │ Bar Chart    │    │ Line Chart   │
│ Boxplot      │    │ Column Chart │    │ Area Chart   │
│              │    │              │    │              │
│ 📊           │    │ 📊           │    │ 📈           │
└──────────────┘    └──────────────┘    └──────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            │
                            ▼
    ┌────────────────────────────────────────────────────────┐
    │ 💡 INSIGHTS & DECISIONS                                │
    │ • Patterns identified                                  │
    │ • Trends discovered                                    │
    │ • Outliers detected                                    │
    │ • Business decisions supported                         │
    └────────────────────────────────────────────────────────┘
```

---

## 🔄 Data Transformation Details

### Apply Function Flow
```
┌──────────────────────────────────────────────────────────┐
│ BEFORE: Raw Column                                       │
├──────────────────────────────────────────────────────────┤
│ Quantity: [1, 2, 1, 3, 1, 2, 4]                         │
└────────────────────┬─────────────────────────────────────┘
                     │
                     │ df['Discount'] = df['Quantity'].apply(
                     │     lambda x: 0.10 if x > 1 else 0
                     │ )
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│ AFTER: Calculated Column                                 │
├──────────────────────────────────────────────────────────┤
│ Quantity: [1,    2,    1,    3,    1,    2,    4   ]   │
│ Discount: [0, 0.10,    0, 0.10,    0, 0.10, 0.10]      │
└──────────────────────────────────────────────────────────┘
```

### GroupBy Aggregation Flow
```
┌──────────────────────────────────────────────────────────┐
│ BEFORE: Individual Transactions                          │
├──────────────────────────────────────────────────────────┤
│ Product    Quantity  Price                               │
│ Laptop          1    1200                                │
│ Phone           2     800                                │
│ Laptop          1    1200                                │
│ Phone           3     800                                │
│ Tablet          1     500                                │
└────────────────────┬─────────────────────────────────────┘
                     │
                     │ df.groupby('Product').agg({
                     │     'Quantity': 'sum',
                     │     'Price': 'mean'
                     │ })
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│ AFTER: Aggregated Summary                                │
├──────────────────────────────────────────────────────────┤
│ Product    Quantity_Sum  Price_Mean                      │
│ Laptop              2        1200                        │
│ Phone               5         800                        │
│ Tablet              1         500                        │
└──────────────────────────────────────────────────────────┘
```

### Pivot Table Transformation
```
┌──────────────────────────────────────────────────────────┐
│ BEFORE: Long Format                                      │
├──────────────────────────────────────────────────────────┤
│ Product    Region   Sales                                │
│ Laptop     North    1200                                 │
│ Laptop     South    1200                                 │
│ Phone      North     800                                 │
│ Phone      East      800                                 │
│ Tablet     West      500                                 │
└────────────────────┬─────────────────────────────────────┘
                     │
                     │ df.pivot_table(
                     │     index='Product',
                     │     columns='Region',
                     │     values='Sales',
                     │     aggfunc='sum'
                     │ )
                     │
                     ▼
┌──────────────────────────────────────────────────────────┐
│ AFTER: Wide Format (Matrix)                              │
├──────────────────────────────────────────────────────────┤
│ Region    North   South   East    West                   │
│ Product                                                   │
│ Laptop     1200    1200      0       0                   │
│ Phone       800       0    800       0                   │
│ Tablet        0       0      0     500                   │
└──────────────────────────────────────────────────────────┘
```

### Merge Operations Visual
```
┌─────────────────────────────────────────────────────────────────┐
│ INNER MERGE (Only Matching)                                     │
└─────────────────────────────────────────────────────────────────┘

DataFrame 1          DataFrame 2              Result
┌──────────┐        ┌──────────┐           ┌──────────┐
│ A  B  C  │        │ A  D  E  │           │ A  B C D E│
│ 1  x  p  │   +    │ 1  m  u  │    =      │ 1  x p m u│
│ 2  y  q  │        │ 3  n  v  │           │ 3  z r n v│
│ 3  z  r  │        └──────────┘           └──────────┘
└──────────┘        (Match on A)

┌─────────────────────────────────────────────────────────────────┐
│ LEFT MERGE (All from Left + Matching from Right)                │
└─────────────────────────────────────────────────────────────────┘

DataFrame 1          DataFrame 2              Result
┌──────────┐        ┌──────────┐           ┌────────────┐
│ A  B  C  │        │ A  D  E  │           │ A  B C D  E│
│ 1  x  p  │   +    │ 1  m  u  │    =      │ 1  x p m  u│
│ 2  y  q  │        │ 3  n  v  │           │ 2  y q NaN NaN│
│ 3  z  r  │        └──────────┘           │ 3  z r n  v│
└──────────┘                                └────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ OUTER MERGE (All from Both)                                     │
└─────────────────────────────────────────────────────────────────┘

DataFrame 1          DataFrame 2              Result
┌──────────┐        ┌──────────┐           ┌────────────┐
│ A  B  C  │        │ A  D  E  │           │ A  B   C D  E│
│ 1  x  p  │   +    │ 1  m  u  │    =      │ 1  x   p m  u│
│ 2  y  q  │        │ 3  n  v  │           │ 2  y   q NaN NaN│
│ 3  z  r  │        │ 4  o  w  │           │ 3  z   r n  v│
└──────────┘        └──────────┘           │ 4  NaN NaN o  w│
                                            └────────────┘
```

---

## 📊 Visualization Decision Tree

```
                    ┌─────────────────────┐
                    │ What do you want    │
                    │ to visualize?       │
                    └──────────┬──────────┘
                               │
            ┌──────────────────┼──────────────────┐
            │                  │                  │
            ▼                  ▼                  ▼
    ┌──────────────┐   ┌──────────────┐  ┌──────────────┐
    │ Distribution │   │ Comparison   │  │ Relationship │
    └──────┬───────┘   └──────┬───────┘  └──────┬───────┘
           │                  │                  │
           │                  │                  │
    ┌──────▼───────┐   ┌──────▼───────┐  ┌──────▼───────┐
    │ One Variable │   │ Categories   │  │ Two Variables│
    └──────┬───────┘   └──────┬───────┘  └──────┬───────┘
           │                  │                  │
           │                  │                  │
    ┌──────▼───────┐   ┌──────▼───────┐  ┌──────▼───────┐
    │ • Histogram  │   │ • Bar Chart  │  │ • Scatter    │
    │ • Boxplot    │   │ • Column     │  │ • Line Chart │
    │ • Density    │   │ • Pie Chart  │  │ • Heatmap    │
    └──────────────┘   └──────────────┘  └──────────────┘

                    ┌─────────────────────┐
                    │ Time Series?        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ • Line Chart        │
                    │ • Area Chart        │
                    │ • Time Series Plot  │
                    └─────────────────────┘
```

---

## 🎨 Chart Type Examples

### Histogram
```
Purpose: Show distribution of numerical data

Frequency
    8 │     ████
    6 │     ████
    4 │     ████  ████
    2 │     ████  ████  ████
    0 │_____|_____|_____|_____
          1     2     3     4
              Quantity

✅ Use for: Understanding data spread, identifying patterns
❌ Avoid for: Categorical data, time series
```

### Boxplot
```
Purpose: Compare distributions and identify outliers

        │
    Max ├─────  ← Maximum (excluding outliers)
        │     │
     Q3 ├─────┤ ← 75th percentile
        │     │
 Median ├─────┤ ← 50th percentile (middle)
        │     │
     Q1 ├─────┤ ← 25th percentile
        │     │
    Min ├─────  ← Minimum (excluding outliers)
        │
        ●       ← Outlier

✅ Use for: Comparing groups, finding outliers
❌ Avoid for: Small datasets, time trends
```

### Bar Chart
```
Purpose: Compare categorical data

Sales ($)
 4000 │  ████
 3000 │  ████
 2000 │  ████  ████
 1000 │  ████  ████  ████
    0 │  ████  ████  ████  ████
      | Laptop Phone Tablet Head

✅ Use for: Comparing categories, showing rankings
❌ Avoid for: Continuous data, trends over time
```

### Line Chart
```
Purpose: Show trends over time

Sales
2400 │              ●
2000 │         ●   ╱
1600 │    ●   ╱   ╱
1200 │ ●     ╱   ●
 800 │      ╱
 400 │     ●
   0 │_________________
     15  16  17  18  19
          January

✅ Use for: Time series, trends, continuous data
❌ Avoid for: Categorical comparisons, distributions
```

---

## 🔍 Missing Data Handling Strategy

```
┌─────────────────────────────────────────────────────────┐
│ MISSING DATA DETECTED                                   │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
            ┌────────────────┐
            │ How much data  │
            │ is missing?    │
            └────────┬───────┘
                     │
        ┌────────────┼────────────┐
        │                         │
        ▼                         ▼
┌──────────────┐          ┌──────────────┐
│ < 5% Missing │          │ > 5% Missing │
└──────┬───────┘          └──────┬───────┘
       │                         │
       ▼                         ▼
┌──────────────┐          ┌──────────────┐
│ DROP ROWS    │          │ FILL VALUES  │
│ dropna()     │          │ fillna()     │
└──────────────┘          └──────┬───────┘
                                 │
                    ┌────────────┼────────────┐
                    │                         │
                    ▼                         ▼
            ┌──────────────┐          ┌──────────────┐
            │ Numerical    │          │ Categorical  │
            │              │          │              │
            │ • Mean       │          │ • Mode       │
            │ • Median     │          │ • 'Unknown'  │
            │ • 0          │          │ • Forward    │
            │ • Interpolate│          │   Fill       │
            └──────────────┘          └──────────────┘
```

---

## 📈 Data Quality Checklist

```
┌─────────────────────────────────────────────────────────┐
│ DATA QUALITY ASSESSMENT                                 │
├─────────────────────────────────────────────────────────┤
│                                                          │
│ ☐ Check for missing values (df.isnull().sum())         │
│ ☐ Verify data types (df.dtypes)                        │
│ ☐ Identify duplicates (df.duplicated().sum())          │
│ ☐ Check for outliers (df.describe(), boxplot)          │
│ ☐ Validate ranges (min/max values)                     │
│ ☐ Verify consistency (unique values)                   │
│ ☐ Check data distribution (histogram)                  │
│ ☐ Validate relationships (correlation)                 │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

**Visual Guide Complete! Use these diagrams alongside the code examples for better understanding.**
