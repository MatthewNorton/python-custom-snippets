from collections import Counter
import re

def check_keywords(text, keywords):
    text = text.lower()
    words = re.findall(r'\b\w+\b', text)
    word_freq = Counter(words)
    
    found_keywords = {}
    for keyword in keywords:
        keyword_lower = keyword.lower()
        found_keywords[keyword] = word_freq.get(keyword_lower, 0)

    return found_keywords
