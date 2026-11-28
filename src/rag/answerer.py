import re


CITATION_PATTERN = re.compile(r"\[([A-Z0-9_-]+)\]")


def extract_numbers(text: str) -> set[str]:
    """Extract numeric values while ignoring comma formatting."""
    return set(re.findall(r"\d+", text.replace(",", "")))


def numeric_guard(answer: str, cited_documents: list[dict]) -> bool:
    """Check whether answer numbers occur in the cited documents."""
    cited_ids = CITATION_PATTERN.findall(answer)

    if not cited_ids:
        return False

    cited_docs = [
        doc for doc in cited_documents
        if doc.get("doc_id") in cited_ids
    ]

    if not cited_docs:
        return False

    answer_without_citations = CITATION_PATTERN.sub("", answer)
    answer_numbers = extract_numbers(answer_without_citations)

    supported_numbers = set()
    for doc in cited_docs:
        supported_numbers.update(extract_numbers(doc.get("text", "")))

    return answer_numbers.issubset(supported_numbers)


def generate_answer(query: str, retrieved_documents: list[dict]) -> str:
    """Generate a deterministic answer only when evidence supports it."""
    query_lower = query.lower()

    if not retrieved_documents:
        return (
            "I cannot answer this question because "
            "no supporting document was retrieved."
        )

    refund_keywords = ["refund", "refundable"]
    if any(keyword in query_lower for keyword in refund_keywords):
        return (
            "I cannot provide a reliable answer because "
            "the retrieved evidence does not clearly support it."
        )

    fee_keywords = ["fee", "tuition", "cost", "charge", "deposit"]
    is_fee_question = any(
        keyword in query_lower for keyword in fee_keywords
    )

    selected_doc = None
    fee_category = None

    if is_fee_question:
        if "hostel" in query_lower:
            fee_category = "hostel"
            required_terms = ["hostel fee"]
        else:
            fee_category = "tuition"
            required_terms = ["annual tuition fee"]

        for doc in retrieved_documents:
            college = doc.get("college", "")
            document_text = doc.get("text", "").lower()

            if (
                doc.get("document_type") == "fee"
                and college
                and college.lower() in query_lower
                and any(term in document_text for term in required_terms)
            ):
                selected_doc = doc
                break

    if selected_doc is None and "bond" in query_lower:
        for doc in retrieved_documents:
            state = doc.get("state", "")

            if (
                doc.get("document_type") == "bond"
                and state
                and state.lower() in query_lower
            ):
                selected_doc = doc
                break

    if selected_doc is None:
        return (
            "I cannot provide a reliable answer because "
            "the retrieved evidence does not clearly support it."
        )

    text = selected_doc.get("text", "")

    if selected_doc.get("document_type") == "fee":
        if fee_category == "hostel":
            pattern = (
                r"hostel fee\s*(?:is|:)\s*Rs\.?\s*([\d,]+)"
            )
        else:
            pattern = (
                r"annual tuition fee\s*(?:is|:)\s*Rs\.?\s*([\d,]+)"
            )

        match = re.search(pattern, text, re.IGNORECASE)

        if not match:
            return "I cannot verify the requested fee."

        amount = int(match.group(1).replace(",", ""))
        formatted_amount = f"{amount:,}"

        fee_label = (
            "hostel fee" if fee_category == "hostel"
            else "annual tuition fee"
        )

        answer = (
            f"The {fee_label} at {selected_doc['college']} "
            f"is Rs {formatted_amount}. "
            f"[{selected_doc['doc_id']}]"
        )

    elif selected_doc.get("document_type") == "bond":
        match = re.search(
            r"Rs\.?\s*([\d,]+)",
            text,
            re.IGNORECASE,
        )

        if not match:
            return "I cannot verify the requested bond amount."

        amount = int(match.group(1).replace(",", ""))
        formatted_amount = f"{amount:,}"

        answer = (
            f"The bond amount for {selected_doc['state']} "
            f"is Rs {formatted_amount}. "
            f"[{selected_doc['doc_id']}]"
        )

    else:
        return "I cannot verify the requested information."

    if not numeric_guard(answer, [selected_doc]):
        return (
            "I cannot provide this answer because "
            "the numeric safety check failed."
        )

    return answer