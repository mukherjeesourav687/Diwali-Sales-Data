import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
# Corrected the file path to include the folder "Diwali Sales Data"
df = pd.read_csv("Diwali-Sales-Data.csv", encoding='unicode_escape')

# --- Data Cleaning ---

# Note: You can uncomment the line below to see the exact column names
# print(df.columns)

# Drop unrelated/blank columns
# Ensure 'Status' and 'unnamed1' (or similar, like 'Unnamed: 12') are the correct names
df.drop(['Status', 'unnamed1'], axis=1, inplace=True)

# Drop rows with null values
df.dropna(inplace=True)

# Change the data type of the 'Amount' column to integer
# If you get an error here, your 'Amount' column might have commas or symbols.
# You could clean it first using: df['Amount'] = df['Amount'].str.replace(',', '').astype(int)
df['Amount'] = df['Amount'].astype('int')


# --- Exploratory Data Analysis ---

# Customer count by Gender
plt.figure(figsize=(6, 4))
ax = sns.countplot(data=df, x='Gender')
for bars in ax.containers:
    ax.bar_label(bars)
plt.title('Customer Count by Gender')
plt.show()

# Total Sales Amount by Gender
sales_by_gender = df.groupby(['Gender'], as_index=False)['Amount'].sum().sort_values(by='Amount', ascending=False)
plt.figure(figsize=(6, 4))
sns.barplot(data=sales_by_gender, x='Gender', y='Amount')
plt.title('Total Sales Amount by Gender')
plt.show()

# Sales Amount by Age Group
plt.figure(figsize=(10, 5))
sales_by_age = df.groupby(['Age Group'], as_index=False)['Amount'].sum().sort_values(by='Amount', ascending=False)
sns.barplot(data=sales_by_age, x='Age Group', y='Amount')
plt.title('Sales Amount by Age Group')
plt.show()

# Top 10 States by Sales Amount
plt.figure(figsize=(15, 5))
sales_by_state = df.groupby(['State'], as_index=False)['Amount'].sum().sort_values(by='Amount', ascending=False).head(10)
sns.barplot(data=sales_by_state, x='State', y='Amount')
plt.title('Top 10 States by Sales Amount')
plt.xticks(rotation=45)
plt.show()

# Count of customers by Marital Status
plt.figure(figsize=(6, 4))
ax = sns.countplot(data=df, x='Marital_Status')
for bars in ax.containers:
    ax.bar_label(bars)
plt.title('Count of Customers by Marital Status')
plt.show()

# Sales Amount by Occupation
plt.figure(figsize=(16, 5))
sales_by_occupation = df.groupby(['Occupation'], as_index=False)['Amount'].sum().sort_values(by='Amount', ascending=False)
sns.barplot(data=sales_by_occupation, x='Occupation', y='Amount')
plt.title('Sales Amount by Occupation')
plt.xticks(rotation=75)
plt.show()

# Sales Amount by Product Category
plt.figure(figsize=(20, 5))
sales_by_category = df.groupby(['Product_Category'], as_index=False)['Amount'].sum().sort_values(by='Amount', ascending=False)
sns.barplot(data=sales_by_category, x='Product_Category', y='Amount')
plt.title('Sales Amount by Product Category')
plt.xticks(rotation=75)
plt.show()

# Top 10 Products by Number of Orders
plt.figure(figsize=(12, 5))
top_products = df.groupby(['Product_ID'], as_index=False)['Orders'].sum().sort_values(by='Orders', ascending=False).head(10)
sns.barplot(data=top_products, x='Product_ID', y='Orders')
plt.title('Top 10 Products by Orders')
plt.xticks(rotation=75)
plt.show()