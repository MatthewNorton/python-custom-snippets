from rembg import remove
from PIL import Image
import os

input_folder = 'input_folder'
output_folder = 'output_folder'

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

for filename in os.listdir(input_folder):
    if filename.endswith('.jpg') or filename.endswith('.png'):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)
        
        with open(input_path, "rb") as inp_file:
            input_image = inp_file.read()

        output_image = remove(input_image)

        with open(output_path, "wb") as out_file:
            out_file.write(output_image)

        print(f"Processed {filename}")

print("Background removal complete.")
