import pandas as pd

# Sample Employee DataFrame
employees = pd.DataFrame({
    'Employee': ['A', 'B', 'C', 'D', 'E'],
    'Department': ['HR', 'IT', 'HR', 'IT', 'Finance'],
    'Salary': [40000, 60000, 50000, 70000, 65000],
    'Experience': [2, 5, 3, 6, 4]
})

# Sample Sales DataFrame
sales = pd.DataFrame({
    'Region': ['East', 'West', 'East', 'North', 'West'],
    'Product': ['Laptop', 'Mobile', 'Laptop', 'Tablet', 'Mobile'],
    'Sales': [5000, 7000, 6000, 4000, 3000],
    'Date': ['2025-01-01', '2025-01-02', '2025-01-03',
             '2025-01-04', '2025-01-05']
})

# Another DataFrame for Merge
df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Aman', 'Ravi', 'Sita']
})

df2 = pd.DataFrame({
    'ID': [2, 3, 4],
    'City': ['Mumbai', 'Delhi', 'Pune']
})

# 1. Average salary for each department
print(employees.groupby('Department')['Salary'].mean())

# 2. Maximum salary in each department
print(employees.groupby('Department')['Salary'].max())

# 3. Total salary paid by each department
print(employees.groupby('Department')['Salary'].sum())

# 4. Count employees in each department
print(employees.groupby('Department')['Employee'].count())

# 5. Average salary and experience for each department
print(employees.groupby('Department')[['Salary', 'Experience']].mean())

# 6. Inner Join
print(pd.merge(df1, df2, on='ID', how='inner'))

# 7. Left Join
print(pd.merge(df1, df2, on='ID', how='left'))

# 8. Right Join
print(pd.merge(df1, df2, on='ID', how='right'))

# 9. Full Outer Join
print(pd.merge(df1, df2, on='ID', how='outer'))

# 10. Records in df1 not in df2
print(df1[~df1['ID'].isin(df2['ID'])])

# 11. Concatenate row-wise
print(pd.concat([df1, df2], axis=0))

# 12. Concatenate column-wise
print(pd.concat([df1, df2], axis=1))

# 13. Concatenate multiple DataFrames and reset index
print(pd.concat([df1, df2], ignore_index=True))

# 14. Concatenate with keys
print(pd.concat([df1, df2], keys=['First', 'Second']))

# 15. Pivot table total sales by region
print(pd.pivot_table(sales, values='Sales',
                     index='Region', aggfunc='sum'))

# 16. Pivot table regions as rows and products as columns
print(pd.pivot_table(sales, values='Sales',
                     index='Region', columns='Product'))

# 17. Average sales for each product in each region
print(pd.pivot_table(sales, values='Sales',
                     index='Region', columns='Product',
                     aggfunc='mean'))

# 18. Convert string date to datetime
sales['Date'] = pd.to_datetime(sales['Date'])
print(sales)

# 19. Extract year, month, day
sales['Year'] = sales['Date'].dt.year
sales['Month'] = sales['Date'].dt.month
sales['Day'] = sales['Date'].dt.day
print(sales)

# 20. Rolling 3-day average
sales.set_index('Date', inplace=True)
print(sales['Sales'].rolling(3).mean())

# 21. Total sales for each product
print(sales.groupby('Product')['Sales'].sum())

# 22. Highest-selling product in each region
print(sales.loc[sales.groupby('Region')['Sales'].idxmax()])

# 23. Merge customer and order DataFrames
customers = pd.DataFrame({
    'CustomerID': [1, 2],
    'CustomerName': ['Raj', 'Priya']
})

orders = pd.DataFrame({
    'CustomerID': [1, 2],
    'OrderAmount': [1000, 2000]
})

print(pd.merge(customers, orders, on='CustomerID'))

# 24. Concatenate monthly sales DataFrames
jan = pd.DataFrame({'Sales': [100, 200]})
feb = pd.DataFrame({'Sales': [300, 400]})

print(pd.concat([jan, feb]))

# 25. Monthly sales by product
sales['MonthName'] = sales.index.month
print(pd.pivot_table(sales, values='Sales',
                     index='MonthName',
                     columns='Product',
                     aggfunc='sum'))

# 26. Weekly sales totals
print(sales['Sales'].resample('W').sum())

# 27. Cumulative sales over time
sales['CumulativeSales'] = sales['Sales'].cumsum()
print(sales)

# 28. Top 3 departments by average salary
avg_salary = employees.groupby('Department')['Salary'].mean()
print(avg_salary.sort_values(ascending=False).head(3))

# 29. Merge three DataFrames
df3 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Age': [22, 25, 30]
})

merged = pd.merge(pd.merge(df1, df2, on='ID', how='outer'),
                  df3, on='ID', how='outer')

print(merged)

# 30. Pivot table with sum, mean, count
print(pd.pivot_table(
    sales,
    values='Sales',
    index='Region',
    aggfunc=['sum', 'mean', 'count']
))
