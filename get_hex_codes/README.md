# Get Image Hex Code Extractor

This script, `get_hex_codes.py`, extracts the most frequent hex color codes from an image. It uses color quantization to reduce the color palette of the image, which helps in obtaining a more diverse set of dominant colors.

## Requirements

- Python 3.x
- Pillow

## Setup

1. Ensure you have Python 3.x installed. You can download it from [Python's official site](https://www.python.org/).
   
2. Install the required Python packages using the following command:
   
    ```sh
    pip install -r requirements.txt
    ```

## Usage

1. Run the script using a Python 3.x interpreter:

    ```sh
    python get_hex_codes.py
    ```

2. You will be prompted to enter the path to your image file. The script supports JPEG, PNG, BMP, and WEBP formats. SVG format is not supported.

3. Enter the full path to your image file and press Enter. The script will then print the top 10 hex color codes in the console.

## Customization

- The script uses color quantization to group similar colors together, thus obtaining a more diverse set of dominant colors. The number of colors used for quantization is set to 50. You can adjust this value in the script (in the `img.quantize(colors=50)` line) to use a different number of colors, which can affect the diversity of the top colors obtained.

## Note

- The hex codes are printed with their frequencies, giving you an idea of the most dominant colors in your image.

## License

This project is [MIT licensed](LICENSE).
