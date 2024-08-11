import PyPDF2
import os
import sys

def merge_pdfs(folder_path, output):
    pdf_merger = PyPDF2.PdfMerger()

    # Get all PDF files in the folder and their last modified times
    pdf_files = [(f, os.path.getmtime(os.path.join(folder_path, f))) 
                 for f in os.listdir(folder_path) if f.endswith('.pdf')]

    # Sort files by last modified time
    pdf_files.sort(key=lambda x: x[1], reverse=True)

    # Merge the PDFs
    for file, _ in pdf_files:
        pdf_merger.append(os.path.join(folder_path, file))

    # Write out the merged PDF
    with open(output, 'wb') as fileobj:
        pdf_merger.write(fileobj)

if __name__ == '__main__':
    if len(sys.argv) == 3:
        folder_path = sys.argv[1]
        output_file = sys.argv[2]
        merge_pdfs(folder_path, output_file)
        print(f'Merged PDFs from {folder_path} into {output_file}')
    else:
        print("Usage: python merge_pdfs.py [folder_path] [output.pdf]")


# python merge_pdfs.py ./input output.pdf

