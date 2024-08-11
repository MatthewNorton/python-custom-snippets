# PDF to JSON Converter

PDF to JSON Converter is a simple Python tool that extracts text content from PDF files and converts it into JSON format. 

## Table of Contents

- [PDF to JSON Converter](#pdf-to-json-converter)
  - [Table of Contents](#table-of-contents)
  - [Installation](#installation)
  - [Usage](#usage)
  - [File Structure](#file-structure)
  - [Testing](#testing)
  - [Contributing](#contributing)
  - [License](#license)

## Installation

Clone the repository and navigate to the project directory. Then, install the required dependencies:

```bash
git clone https://github.com/your-username/pdf-to-json-converter.git
cd pdf-to-json-converter
pip install -r requirements.txt
```

## Usage

Modify the `pdf_file_path` and `json_file_path` variables in the `src/pdf_to_json_converter.py` script to point to your specific PDF file and the desired location for the JSON output. Then run the script:

```bash
python /src/pdf_to_json.py
```

## File Structure

```
pdf-to-json/
│
├── src/
│   ├── pdf_to_json.py  # Main Python script
│
├── data/
│   ├── input.pdf                 # Example PDF input file
│   ├── output.json               # Example JSON output file
│
├── tests/
│   ├── test_pdf_to_json.py       # Unit tests
│
├── requirements.txt              # Required Python libraries
├── LICENSE                       # License information
└── README.md                     # Project description and usage guide
```

## Testing

To run the tests, execute the following command:

```bash
python -m unittest tests/test_pdf_to_json.py
```

Make sure the test files are set up with a sample PDF and expected JSON output.

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

[MIT](https://choosealicense.com/licenses/mit/)
