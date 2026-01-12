from preprocess import preprocess_text

def job_to_text(job: dict) -> str:
    parts = [
        job["company"],
        job["role"],
        " ".join(job["skills"]),
        job["description"]
    ]
    return " ".join(parts)


def build_documents(jobs: list):
    documents = {}
    for job in jobs:
        doc_id = job["id"]
        text = job_to_text(job)
        tokens = preprocess_text(text)
        documents[doc_id] = tokens
    return documents
