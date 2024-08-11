from PIL import Image
from collections import Counter
import os
import json
import sys

def get_top_hex_codes(image_path):
    """Extract the top 10 most common hex color codes from an image."""
    
    # Check if the file exists
    if not os.path.exists(image_path):
        print(f"Error: The file '{image_path}' does not exist.")
        return
    
    # Check if the file format is supported
    _, ext = os.path.splitext(image_path)
    if ext.lower() not in ['.jpg', '.jpeg', '.png', '.bmp', '.webp']:
        print(f"Unsupported file format: {ext}")
        return

    # Open the image file
    with Image.open(image_path) as img:
        # Convert image to RGB (if not already in that format)
        img = img.convert('RGB')
        
        # Reduce the number of colors using quantization
        img = img.quantize(colors=5).convert('RGB')
        
        # Get image data
        image_data = list(img.getdata())
        
        # Create a list of unique colors and their counts
        pixel_counts = Counter(image_data)

        # Get the top 10 most common pixel values
        top_10_pixel_values = pixel_counts.most_common(10)

        # Convert the top 10 pixel values to hex codes
        top_10_hex_codes = [f"#{r:02x}{g:02x}{b:02x}" for (r, g, b), _ in top_10_pixel_values]
        
        return top_10_hex_codes

def main():
    """Main function to handle user input and save hex codes to a JSON file."""
    
    # Prompt user for image path
    image_path = input("Please enter the full path to your image: ")

    # Process the image and retrieve hex codes
    top_hex_codes = get_top_hex_codes(image_path)
    if top_hex_codes:
        # Ensure the output directory exists
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)
        
        # Define the output file path
        output_file_path = os.path.join(output_dir, "hex_codes.json")
        
        # Write the hex codes to a JSON file
        with open(output_file_path, 'w') as json_file:
            json.dump({"hexCodes": top_hex_codes}, json_file, indent=4)
        
        print(f"Hex codes successfully written to {output_file_path}")
    else:
        print("No hex codes were generated.")
    
    # Keep the console window open after execution
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
