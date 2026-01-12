import re

STOPWORDS = {
    "the", "is", "and", "to", "of", "in", "a", "for", "on", "with", "by", "an","intern", "internship", "trainee", "fresher", "role"
}

def preprocess_text(text: str):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    tokens = text.split()
    tokens = [t for t in tokens if t not in STOPWORDS]
    return tokens
