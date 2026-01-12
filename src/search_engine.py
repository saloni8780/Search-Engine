from load_data import load_jobs
from index_builder import build_documents
from inverted_index import build_inverted_index
from ranking import compute_idf, rank_jobs


def main():
    
    jobs = load_jobs()
    documents = build_documents(jobs)
    inverted_index, doc_lengths = build_inverted_index(documents)
    idf = compute_idf(inverted_index, len(documents))

    print("✅ SkillMatch Search Engine Ready")
    print("Type your query (or 'exit' to quit)")

    
    while True:
        query = input("\nEnter search query: ").strip()

        if query.lower() == "exit":
            print("Exiting search engine")
            break

        if not query:
            print("Please enter a valid query")
            continue

        results = rank_jobs(
            query=query,
            jobs=jobs,
            documents=documents,
            inverted_index=inverted_index,
            idf=idf
        )

        
        if not results:
            print("No relevant jobs found.")
            continue

        # ---- Display results ----
        print("\n Top Results:")
        for job_id, score in results[:5]:
            job = next(j for j in jobs if j["id"] == job_id)
            print(
                f"- {job['company']} | {job['role']} "
                f"(Score: {score:.2f})"
            )


if __name__ == "__main__":
    main()
