import nltk
import spacy
from nltk.tokenize import word_tokenize

nlp = spacy.load("en_core_web_sm")

def nltk_analyze(text):
    words = word_tokenize(text.lower())
    freq = nltk.FreqDist(words)
    return freq

def spacy_analyze(text):
    doc = nlp(text)
    entities = {ent.text: ent.label_ for ent in doc.ents}
    return entities
