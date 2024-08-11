from PIL import Image
import os

def convert_to_webp(input_path, output_path=None, quality=80):
    """
    Convert an image to WebP format.

    Parameters:
    - input_path (str): Path to the input image.
    - output_path (str, optional): Path to save the converted WebP image.
                                  If None, the input filename will be used with a .webp extension.
    - quality (int, optional): Quality of the resulting WebP image, a value between 0 (worst) to 100 (best).
                               Default is 80.

    Returns:
    - str: Path to the converted WebP image.
    """

    # If no output path is specified, replace the input extension with .webp
    if output_path is None:
        output_path = os.path.splitext(input_path)[0] + '.webp'
    
    # Open the image using Pillow
    image = Image.open(input_path)
    
    # Save as WebP
    image.save(output_path, 'WEBP', quality=quality)

    return output_path

if __name__ == "__main__":
    input_image_path = input("Enter the path to the image you want to convert: ")
    output_image_path = input("Enter the desired path for the WebP file (or leave blank to use the input filename): ")
    output_image_path = output_image_path if output_image_path else None
    quality_val = int(input("Enter desired quality (0-100, default is 80): ") or 80)

    try:
        result_path = convert_to_webp(input_image_path, output_image_path, quality_val)
        print(f"Image successfully converted to {result_path}")
    except Exception as e:
        print(f"An error occurred: {e}")
