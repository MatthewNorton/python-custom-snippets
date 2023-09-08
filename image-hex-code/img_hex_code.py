from PIL import Image
from collections import Counter
import os

def get_top_hex_codes(image_path):
    # Check if the file format is supported
    _, ext = os.path.splitext(image_path)
    if ext.lower() not in ['.jpg', '.jpeg', '.png', '.bmp', '.webp']:
        print(f"Unsupported file format: {ext}")
        return

    # Open an image file
    with Image.open(image_path) as img:
        # Convert image to RGB (if not already in that format)
        img = img.convert('RGB')
        
        # Reduce the number of colors using quantization
        img = img.quantize(colors=50).convert('RGB')
        
        # Get image data
        image_data = list(img.getdata())
        
        # Create a Counter object to count pixel values
        pixel_counts = Counter(image_data)
        
        # Find the top 10 most common pixel values
        top_10_pixel_values = pixel_counts.most_common(10)
        
        # Convert the top 10 pixel values to hex codes
        top_10_hex_codes = [f'#{r:02x}{g:02x}{b:02x}' for (r, g, b), _ in top_10_pixel_values]
        
        return top_10_hex_codes

# Prompt user for image path
image_path = input("Please enter the path to your image: ")

top_hex_codes = get_top_hex_codes(image_path)
if top_hex_codes:
    for i, hex_code in enumerate(top_hex_codes):
        print(f"{hex_code}")
        # print(f"Rank {i+1}: {hex_code}")
