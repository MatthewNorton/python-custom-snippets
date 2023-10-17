from pdf_reader import read_pdf
from keyword_checker import check_keywords
from collections import Counter
import re
import nltk
import spacy
from nltk.tokenize import word_tokenize

# Initialize spaCy
nlp = spacy.load("en_core_web_sm")

def nltk_analyze(text):
    words = word_tokenize(text.lower())
    freq = nltk.FreqDist(words)
    return freq

def spacy_analyze(text):
    doc = nlp(text)
    entities = {ent.text: ent.label_ for ent in doc.ents}
    return entities

def main():
    # Path to the PDF file
    file_path = input("Please enter the path to the PDF file you want to check: ")
    
    # List of keywords you expect to be in an ATS-friendly resume
    keywords = ["Experience", "Education", "Skills", "Projects", "Certifications"]
    
    # Extract text from the PDF
    text = read_pdf(file_path)
    
    # Check for keywords
    found_keywords = check_keywords(text, keywords)
    
    # NLTK Frequency Analysis
    freq = nltk_analyze(text)
    
    # spaCy Entity Recognition
    entities = spacy_analyze(text)
    
    # Print results
    print("Keyword Check:")
    for keyword, count in found_keywords.items():
        print(f"{keyword}: {'Found' if count > 0 else 'Not Found'}")
        
    print("\nNLTK Frequency Analysis:")
    for word, frequency in freq.items():
        print(f"{word}: {frequency}")

    print("\nspaCy Named Entity Recognition:")
    for entity, label in entities.items():
        print(f"{entity} ({label})")

if __name__ == "__main__":
    main()
