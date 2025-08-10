import pandas as pd

# Load the file
file_path = "messy_data.xlsx"  # Or messy_data.csv
df = pd.read_excel(file_path)  # use pd.read_csv() if CSV

# 1. Remove duplicates
df = df.drop_duplicates()

# 2. Fill missing values (optional)
df = df.fillna("N/A")  # or use fillna(method='ffill') to forward fill

# 3. Filter unwanted rows (example: remove rows where 'Status' is 'Cancelled')
if 'Status' in df.columns:
    df = df[df['Status'] != 'Cancelled']

# 4. Save the clean file
df.to_excel("cleaned_data.xlsx", index=False)

print("Cleaning complete. File saved as cleaned_data.xlsx")
