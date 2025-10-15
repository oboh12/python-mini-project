import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create a sample dataset
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    'Sales': [2500, 2700, 3000, 2800, 3200, 3500, 3600, 3900, 4100, 3800, 4000, 4300]
}

# Step 2: Convert to DataFrame
df = pd.DataFrame(data)

# Step 3: Display the dataset
print("=== Monthly Sales Data ===")
print(df)

# Step 4: Plot line chart
plt.figure(figsize=(8, 5))
plt.plot(df['Month'], df['Sales'], marker='o', linestyle='-', linewidth=2)
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales ($)')
plt.grid(True)
plt.show()