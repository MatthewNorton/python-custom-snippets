import os
import shutil

# Prompt the user for the source and destination directory paths
source_dir = input("Enter the full path to the source directory: ")
target_dir = input("Enter the full path to the destination directory: ")

# Validate whether the provided source directory exists
if not os.path.isdir(source_dir):
    print(f"The source directory {source_dir} does not exist.")
    exit(1)

# Create the destination directory if it does not exist
if not os.path.exists(target_dir):
    os.makedirs(target_dir)

# Walk through all the files in the source directory
for subdir, dirs, files in os.walk(source_dir):
    for file in files:
        if file.lower().endswith('.pdf'):
            # Create full file paths
            source_file_path = os.path.join(subdir, file)
            target_file_path = os.path.join(target_dir, file)

            # Append a number to the filename if a file with the same name already exists
            base, extension = os.path.splitext(target_file_path)
            counter = 1
            while os.path.exists(target_file_path):
                target_file_path = f"{base}_{counter}{extension}"
                counter += 1

            # Copy the file to the destination directory
            shutil.copy2(source_file_path, target_file_path)
            print(f"Copied: {target_file_path}")
