import pandas as pd
import os
import json

def convert_file(input_path, output_format):
    # Detect current format from file extension
    _, ext = os.path.splitext(input_path)
    ext = ext.lower()

    # Load data into DataFrame
    if ext == ".csv":
        df = pd.read_csv(input_path)
    elif ext == ".xlsx":
        df = pd.read_excel(input_path)
    elif ext == ".json":
        with open(input_path, 'r') as f:
            data = json.load(f)
        df = pd.DataFrame(data)
    else:
        print("Unsupported input format.")
        return

    # Output file name
    base_name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = f"{base_name}_converted.{output_format}"

    # Save in requested format
    if output_format == "csv":
        df.to_csv(output_path, index=False)
    elif output_format == "xlsx":
        df.to_excel(output_path, index=False)
    elif output_format == "json":
        df.to_json(output_path, orient="records", indent=2)
    else:
        print("Unsupported output format.")
        return

    print(f"✅ Converted and saved as: {output_path}")

# Example usage:
# Convert CSV to Excel
convert_file("samp.csv", "xlsx")

# Convert Excel to CSV
# convert_file("sample_data.xlsx", "csv")

# Convert CSV to JSON
# convert_file("sample_data.csv", "json")

# Convert JSON to CSV
# convert_file("sample_data.json", "csv")
