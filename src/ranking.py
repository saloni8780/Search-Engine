import math
from collections import defaultdict
from preprocess import preprocess_text


def compute_idf(inverted_index: dict, total_docs: int):
    idf = {}
    for token, docs in inverted_index.items():
        idf[token] = math.log((total_docs + 1) / (1 + len(docs))) + 1
    return idf


def rank_jobs(
    query: str,
    jobs: list,
    documents: dict,
    inverted_index: dict,
    idf: dict
):
    query_tokens = preprocess_text(query)
    scores = defaultdict(float)

    
    for token in query_tokens:
        if token not in inverted_index:
            continue

        for job_id, freq in inverted_index[token].items():
            tf = freq
            scores[job_id] += tf * idf.get(token, 0)

    
    for job in jobs:
        job_id = job["id"]
        job_skills = [s.lower() for s in job["skills"]]

        skill_matches = sum(
            1 for token in query_tokens if token in job_skills
        )

        scores[job_id] += skill_matches * 2.0  

    
    ranked_results = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    ranked_results = [
        (job_id, score) for job_id, score in ranked_results if score >  0
    ]
    return ranked_results