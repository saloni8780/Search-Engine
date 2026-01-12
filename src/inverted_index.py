from collections import defaultdict

def build_inverted_index(documents: dict):
    """
    documents: {
        job_id: [token1, token2, token3, ...]
    }
    """
    inverted_index = defaultdict(dict)
    doc_lengths = {}

    for doc_id, tokens in documents.items():
        doc_lengths[doc_id] = len(tokens)

        for token in tokens:
            if doc_id not in inverted_index[token]:
                inverted_index[token][doc_id] = 0
            inverted_index[token][doc_id] += 1

    return inverted_index, doc_lengths
