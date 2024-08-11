# Batch Background Removal

This repository contains a Python script to batch remove backgrounds from images using the `rembg` library.

## Requirements

- Python 3
- rembg
- Pillow

## Installation

1. **Clone the Repository**: Clone this repository to your local machine.

2. **Install Python**: If you don't have Python installed, you can download and install it from [Python's official website](https://www.python.org/downloads/).

3. **Install Required Libraries**: Navigate to the cloned repository directory in your terminal or command prompt and run the following commands:

   ```bash
   pip install rembg
   pip install pillow
   ```

## Usage

1. **Prepare Your Images**: Place all the images you want to process in a folder named `input_folder` within the same directory as the script.

2. **Run the Script**: Open a terminal or command prompt, navigate to the directory containing the script, and execute:

   ```bash
   python remove_white_background.py
   ```

   Ensure the script is saved with the name `remove_white_background.py`.

3. **Check the Output**: Once completed, the processed images without backgrounds will be saved in the `output_folder` directory.

## Customization

You can customize the input and output folders by modifying the `input_folder` and `output_folder` variables in the script.


## License
MIT
