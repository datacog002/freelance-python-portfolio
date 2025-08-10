import os

# Folder path where files to rename are stored
folder_path = "rename_sample/"  # Create this folder inside FileRenamer/

# Naming pattern
base_name = "file"  # Can be 'image', 'invoice', 'report', etc.
extension_filter = ".txt"  # Rename only files with this extension (e.g., .jpg, .pdf, .png)

# Create the folder and test files if not exists
os.makedirs(folder_path, exist_ok=True)

# Rename logic
files = [f for f in os.listdir(folder_path) if f.endswith(extension_filter)]

for index, file_name in enumerate(files, start=1):
    new_name = f"{base_name}_{index:03}{extension_filter}"
    src = os.path.join(folder_path, file_name)
    dst = os.path.join(folder_path, new_name)
    os.rename(src, dst)
    print(f"Renamed: {file_name} → {new_name}")

print("✅ All files renamed.")
