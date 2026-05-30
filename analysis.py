import pandas as pd

# Load the data you just scraped
df = pd.read_csv('data.csv')

# 1. Explore data structure
print("--- Data Info ---")
print(df.info())

# 2. View the first few rows
print("\n--- First 5 Rows ---")
print(df.head())

# 3. Identify basic stats (e.g., how many books are there?)
print("\n--- Summary ---")
print(df.describe())

# Instead of your previous line, use this:
# This removes everything that is NOT a digit or a decimal point
df['Price'] = df['Price'].str.replace(r'[^\d.]', '', regex=True).astype(float)

# Now check the data types to ensure it worked
print(df.info())
print(f"Average Book Price: £{df['Price'].mean():.2f}")

import matplotlib.pyplot as plt

# Generate the bar chart
plt.figure(figsize=(10, 6))
plt.bar(df['Title'], df['Price'], color='skyblue')
plt.xticks(rotation=45, ha='right')
plt.title('Book Prices')
plt.xlabel('Book Title')
plt.ylabel('Price (£)')
plt.tight_layout()

# Save and show
plt.savefig('visualization.png')
print("Visualization saved as visualization.png!")
plt.show()