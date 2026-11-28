import json
import re
from pathlib import Path

from src.rag.retriever import HybridRetriever
from src.rag.answerer import generate_answer, numeric_guard

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS_PATH = ROOT / "data" / "questions.json"


def load_questions():
    with open(QUESTIONS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def extract_citations(answer: str) -> list[str]:
    return re.findall(r"\[([A-Z0-9_-]+)\]", answer)


def is_refusal(answer):
    phrases = [
        "cannot answer",
        "cannot provide",
        "cannot verify",
        "does not clearly support",
        "no supporting document",
        "safety check failed",
    ]
    return any(p in answer.lower() for p in phrases)

def demonstrate_unresolved_numeric_failure():
    """Demonstrate that numeric presence does not verify field meaning."""
    document = {
        "doc_id": "DEMO_FEE_2026",
        "text": (
            "Annual tuition fee is Rs 1,00,000. "
            "Hostel fee is Rs 50,000."
        ),
    }

    wrong_answer = (
        "The annual tuition fee is Rs 50,000 [DEMO_FEE_2026]"
    )

    guard_result = numeric_guard(wrong_answer, [document])

    print("Example: wrong fee field")
    print("Expected annual tuition fee: Rs 1,00,000")
    print("Incorrect answer: Rs 50,000 (this is the hostel fee)")
    print("Numeric guard accepted the incorrect answer:", guard_result)
    print(
        "Why unresolved: the guard checks whether a number exists "
        "in the cited document, not whether it belongs to the "
        "requested fee field."
    )

def evaluate():
    retriever = HybridRetriever()
    questions = load_questions()

    answerable = [q for q in questions if q["answerable"]]
    unanswerable = [q for q in questions if not q["answerable"]]

    recall_hits = 0
    reciprocal_ranks = []
    citation_correct = 0
    citation_total = 0
    numeric_correct = 0
    numeric_total = 0
    refusal_correct = 0
    failures = []

    for question in questions:
        query = question["query"]
        expected_ids = question["expected_doc_ids"]

        retrieved = retriever.retrieve(query, top_k=5)
        retrieved_ids = [doc["doc_id"] for doc in retrieved]

        answer = generate_answer(query, retrieved)
        citations = extract_citations(answer)

        if question["answerable"]:
            matching_ranks = [
                rank
                for rank, doc_id in enumerate(retrieved_ids, start=1)
                if doc_id in expected_ids
            ]

            if matching_ranks:
                recall_hits += 1
                reciprocal_ranks.append(1 / matching_ranks[0])
            else:
                reciprocal_ranks.append(0)

            for citation in citations:
                citation_total += 1
                if citation in expected_ids:
                    citation_correct += 1

            if re.search(r"\d", answer):
                numeric_total += 1
                if numeric_guard(answer, retrieved):
                    numeric_correct += 1

            if not matching_ranks or not citations:
                failures.append({
                    "query": query,
                    "expected": expected_ids,
                    "retrieved": retrieved_ids,
                    "answer": answer,
                    "reason": (
                        "Expected document not retrieved in top 5."
                        if not matching_ranks
                        else "No citation generated."
                    ),
                })

        else:
            if is_refusal(answer):
                refusal_correct += 1
            else:
                failures.append({
                    "query": query,
                    "expected": [],
                    "retrieved": retrieved_ids,
                    "answer": answer,
                    "reason": "System answered an unanswerable question.",
                })

    recall = recall_hits / len(answerable) if answerable else 0
    mrr = (
        sum(reciprocal_ranks) / len(reciprocal_ranks)
        if reciprocal_ranks else 0
    )
    citation_precision = (
        citation_correct / citation_total if citation_total else 0
    )
    numeric_faithfulness = (
        numeric_correct / numeric_total if numeric_total else 0
    )
    refusal_accuracy = (
        refusal_correct / len(unanswerable) if unanswerable else 0
    )   

    print("\n========== RAG EVALUATION RESULTS ==========\n")
    print(f"{'Metric':<25} {'Score':>10} {'Count':>15}")
    print("-" * 52)

    print(f"{'Recall@5':<25} {recall:>9.2%} {recall_hits}/{len(answerable)}")
    print(f"{'MRR':<25} {mrr:>9.3f} {len(answerable):>15}")
    print(
        f"{'Citation precision':<25} {citation_precision:>9.2%} "
        f"{citation_correct}/{citation_total}"
    )
    print(
        f"{'Numeric faithfulness':<25} {numeric_faithfulness:>9.2%} "
        f"{numeric_correct}/{numeric_total}"
    )
    print(
        f"{'Refusal accuracy':<25} {refusal_accuracy:>9.2%} "
        f"{refusal_correct}/{len(unanswerable)}"
    )

    print("\nTotal questions:", len(questions))
    print("Answerable:", len(answerable))
    print("Unanswerable:", len(unanswerable))

    print("\n========== UNRESOLVED FAILURE ==========\n")

    if failures:
        failure = failures[0]
        print("Evaluation failure:")
        print("Question:", failure["query"])
        print("Expected documents:", failure["expected"])
        print("Retrieved documents:", failure["retrieved"])
        print("Generated answer:", failure["answer"])
        print("Failure reason:", failure["reason"])
    else:
        print("No failure detected in the 40-question evaluation.")

    print("\nKnown limitation demonstration:")
    demonstrate_unresolved_numeric_failure()

    print("\n========================================")

if __name__ == "__main__":
    evaluate()
