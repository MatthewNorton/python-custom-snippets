from PIL import Image
import os
from rembg import remove

input_folder = 'input_folder'
output_folder = 'output_folder'

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

blend_factor = 0.5  # Adjust this value between 0 and 1 to control the blending

for filename in os.listdir(input_folder):
    if filename.endswith('.jpg') or filename.endswith('.png'):
        input_path = os.path.join(input_folder, filename)
        output_filename = os.path.splitext(filename)[0] + '.png'
        output_path = os.path.join(output_folder, output_filename)

        with open(input_path, "rb") as inp_file:
            input_image_data = inp_file.read()

        output_image_data = remove(input_image_data)
        output_image = Image.open(io.BytesIO(output_image_data))
        input_image = Image.open(input_path)

        # Blend the original image with the processed image
        blended_image = Image.blend(input_image.convert("RGBA"), output_image.convert("RGBA"), blend_factor)

        blended_image.save(output_path)

        print(f"Processed {filename}")

print("Background removal complete.")
