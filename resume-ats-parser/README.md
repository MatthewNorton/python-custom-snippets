# ATS Resume Checker

This project helps to check if your PDF resume is ATS-friendly. It's built with Python and utilizes the PyPDF2 library to read PDF files.

## Features

- Reads a PDF resume and extracts the text content.
- Checks for the presence of predefined keywords relevant to job applications.
- Outputs whether each keyword is found or not.

## Prerequisites

- Python 3.x
- pip

## Installation

1. Clone this repository or download as ZIP and extract.

    ```bash
    git clone https://github.com/your_username/ats_resume_checker.git
    ```

2. Navigate to the project directory.

    ```bash
    cd ats_resume_checker
    ```

3. Install required packages.

    ```bash
    pip install -r requirements.txt
    ```

## Usage

1. Add your PDF resume to the `test_resumes` directory.

2. Navigate to the `src` directory in your terminal.

    ```bash
    cd src
    ```

3. Run the `main.py` script.

    ```bash
    python main.py
    ```

4. The script will read the PDF and check for the presence of predefined keywords, then output the results.

## Customization

You can customize the list of keywords to be checked by editing the `keywords` list in `main.py`.


Feel free to expand this README with additional sections such as "Contributing," "License," or anything else you think would be useful.