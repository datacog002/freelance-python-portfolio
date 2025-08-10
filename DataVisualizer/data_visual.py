import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
file_path = "sample_data.csv"  # You can reuse the one from Day 4
df = pd.read_csv(file_path)

# Bar chart: Name vs Age
plt.figure(figsize=(8, 5))
plt.bar(df["Name"], df["Age"], color="skyblue")
plt.title("Age of People")
plt.xlabel("Name")
plt.ylabel("Age")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

# Pie chart: Age distribution
plt.figure(figsize=(6, 6))
plt.pie(df["Age"], labels=df["Name"], autopct="%1.1f%%", startangle=140)
plt.title("Age Distribution")
plt.tight_layout()
plt.savefig("pie_chart.png")
plt.close()

print("✅ Charts generated and saved as bar_chart.png and pie_chart.png")
