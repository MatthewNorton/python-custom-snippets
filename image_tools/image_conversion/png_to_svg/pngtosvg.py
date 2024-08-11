import subprocess
from PIL import Image

def png_to_svg(png_path, svg_path):
    # Convert PNG to PBM (Portable Bitmap Format), as potrace typically requires this format
    image = Image.open(png_path).convert(mode="1")  # Convert to binary image
    pbm_path = png_path + ".pbm"
    image.save(pbm_path)

    # Now, we'll use subprocess to call potrace on the PBM file
    cmd = ["potrace", pbm_path, "-s", "-o", svg_path]
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    input_png = input("Enter the path of the PNG file: ")
    output_svg = input("Enter the desired path for the SVG file: ")

    try:
        png_to_svg(input_png, output_svg)
        print("Conversion complete!")
    except subprocess.CalledProcessError:
        print("There was an error in the conversion process. Ensure 'potrace' is correctly installed and available in the system's PATH.")
