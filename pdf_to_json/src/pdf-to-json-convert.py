import json
from pathlib import Path
from pdfminer.high_level import extract_text

def pdf_to_json(pdf_path, json_path):
    # Extracting text from PDF
    text = extract_text(str(pdf_path))
    
    # Splitting text into pages using form feed character
    pages = text.split('\f')
    
    # Structuring pages into a JSON-friendly format
    json_data = {'pages': []}
    for page_number, content in enumerate(pages):
        json_data['pages'].append({'page_number': page_number, 'content': content.strip()})
    
    # Writing JSON data to a file
    with open(json_path, 'w') as file:
        json.dump(json_data, file, indent=4)

    print(f"PDF content from {pdf_path} has been successfully converted to JSON and saved to {json_path}")

# Get the directory containing this script
script_dir = Path(__file__).parent

# Define the PDF path relative to the script's directory
pdf_path = script_dir / '..' / 'data' / 'Matthew-Norton-Resume.pdf'
pdf_path = pdf_path.resolve() # Resolve the actual path

# Define the JSON path similarly
json_path = script_dir / '..' / 'data' / 'output.json'
json_path = json_path.resolve()

# Call the function to convert PDF to JSON
pdf_to_json(pdf_path, json_path)
