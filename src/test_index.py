from src.load_data import load_jobs
from src.index_builder import build_documents
from src.inverted_index import build_inverted_index

jobs = load_jobs()
documents = build_documents(jobs)
inverted_index, doc_lengths = build_inverted_index(documents)

print(f"Total unique tokens: {len(inverted_index)}")

sample_tokens = list(inverted_index.keys())[:10]
for token in sample_tokens:
    print(token, "→", inverted_index[token])
