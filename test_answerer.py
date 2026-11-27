from src.rag.retriever import HybridRetriever
from src.rag.answerer import generate_answer, numeric_guard


def main():
    retriever = HybridRetriever()

    query = (
        "What is the annual tuition fee at "
        "Sunrise Medical College for 2026-27?"
    )

    documents = retriever.retrieve(query, top_k=5)
    answer = generate_answer(query, documents)

    print("\nQuestion:", query)
    print("\nGenerated answer:")
    print(answer)

    print("\nNumeric guard:", numeric_guard(answer, documents))

    unsafe_answer = (
        "The annual tuition fee is Rs 9999999 "
        "[FEE_1_2026-27]"
    )

    print(
        "Unsafe answer accepted:",
        numeric_guard(unsafe_answer, documents),
    )


if __name__ == "__main__":
    main()