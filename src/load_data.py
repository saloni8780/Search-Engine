import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

def load_jobs():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        jobs = json.load(f)
    return jobs


if __name__ == "__main__":
    jobs = load_jobs()
    print(f"Loaded {len(jobs)} job postings")
    for job in jobs:
        print(job["id"], "→", job["role"])
