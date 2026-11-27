
from src.rag.retriever import HybridRetriever


def main():
    retriever = HybridRetriever()

    query = (
        "What is the annual tuition fee at "
        "Sunrise Medical College for 2026-27?"
    )

    results = retriever.retrieve(query, top_k=5)

    print("\nQuery:", query)
    print("\nTop retrieved documents:")

    for result in results:
        print(
            result["doc_id"],
            "|",
            result["session_year"],
            "|",
            result["citation"],
            "|",
            result["retrieval_score"],
        )


if __name__ == "__main__":
    main()
