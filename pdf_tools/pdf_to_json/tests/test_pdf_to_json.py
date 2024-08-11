import sys
import unittest
import json
from pathlib import Path

# Add the root directory to the system path
sys.path.append(str(Path(__file__).parent.parent))

# Now, you should be able to import the function from the src directory
from src.pdf_to_json_convert import pdf_to_json

class TestPdfToJson(unittest.TestCase):
    def test_pdf_to_json(self):
        # Get the directory containing this test file
        test_dir = Path(__file__).parent

        # Define paths for the test PDF and JSON files
        pdf_path = test_dir.parent / 'data' / 'input.pdf'
        json_path = test_dir.parent / 'data' / 'test_output.json'

        # Call the function to convert PDF to JSON
        pdf_to_json(pdf_path, json_path)

        # Read the generated JSON file
        with open(json_path, 'r') as file:
            json_data = json.load(file)

        # Check that the JSON data has the expected structure
        self.assertIn('pages', json_data)
        self.assertIsInstance(json_data['pages'], list)
        
        # You can add more assertions here to check the contents of the JSON data
        
        # Clean up by removing the test output JSON file
        json_path.unlink()

if __name__ == '__main__':
    unittest.main()
