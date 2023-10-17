from PyPDF2 import PdfReader

def read_pdf(file_path):
    with open(file_path, 'rb') as f:
        reader = PdfReader(f)
        num_pages = len(reader.pages)

        text = ""
        for i in range(num_pages):
            text += reader.pages[i].extract_text()

    return text
