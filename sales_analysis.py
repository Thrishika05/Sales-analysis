# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read the dataset
data = pd.read_csv('sales_data.csv')

# Step 2: Basic data analysis
print("📊 Total Revenue:", data['Revenue'].sum())
print("🏆 Top Product:", data.groupby('Product')['Revenue'].sum().idxmax())

# Step 3: Visualize data
monthly_revenue = data.groupby('Month')['Revenue'].sum()

monthly_revenue.plot(kind='bar', color='skyblue')
plt.title('Monthly Sales Revenue')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.tight_layout()
plt.show()
