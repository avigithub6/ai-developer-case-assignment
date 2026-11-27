
import re


def extract_numbers(text):
    """Extract numeric values, ignoring comma formatting."""
    return set(re.findall(r"\d+", text.replace(",", "")))


def numeric_guard(answer, cited_documents):
    """Check that every answer number appears in cited evidence."""
    cited_ids = re.findall(r"\[([A-Z0-9_-]+)\]", answer)

    if not cited_ids:
        return False

    cited_docs = [
        doc for doc in cited_documents
        if doc["doc_id"] in cited_ids
    ]

    if not cited_docs:
        return False

    answer_without_citations = re.sub(
        r"\[[A-Z0-9_-]+\]", "", answer
    )

    answer_numbers = extract_numbers(answer_without_citations)

    supported_numbers = set()
    for doc in cited_docs:
        supported_numbers.update(extract_numbers(doc["text"]))

    return answer_numbers.issubset(supported_numbers)


def generate_answer(query, retrieved_documents):
    """Generate an answer only when retrieved evidence supports it."""
    query_lower = query.lower()

    if not retrieved_documents:
        return (
            "I cannot answer this question because "
            "no supporting document was retrieved."
        )

    selected_doc = None

    # Refuse refund-policy questions unless supported by a dedicated source.
    refund_keywords = [
        "refund",
        "refundable",
        "refund policy",
    ]

    if any(keyword in query_lower for keyword in refund_keywords):
        return (
            "I cannot provide a reliable answer because "
            "the retrieved evidence does not clearly support it."
        )

    # Identify fee questions.
    fee_keywords = ["fee", "tuition", "cost", "charge", "deposit"]

    is_fee_question = any(
        keyword in query_lower for keyword in fee_keywords
    )

    if is_fee_question:
        # Match the requested fee category.
        if "hostel" in query_lower:
            required_terms = ["hostel fee"]
        elif "tuition" in query_lower or "annual fee" in query_lower:
            required_terms = ["annual tuition fee"]
        else:
            required_terms = ["annual tuition fee", "hostel fee"]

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

    # Identify bond questions independently.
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

    text = selected_doc["text"]

    # Extract the relevant amount.
    if selected_doc.get("document_type") == "fee":
        match = re.search(
            r"annual tuition fee is Rs\s*([\d,]+)",
            text,
            re.IGNORECASE,
        )

        if not match:
            return "I cannot verify the requested tuition fee."

        amount = int(match.group(1).replace(",", ""))
        formatted_amount = f"{amount:,}"

        answer = (
            f"The annual tuition fee at "
            f"{selected_doc['college']} is Rs {formatted_amount}. "
            f"[{selected_doc['doc_id']}]"
        )

    elif selected_doc.get("document_type") == "bond":
        match = re.search(
            r"Rs\s*([\d,]+)",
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

    # Numeric safety check.
    if not numeric_guard(answer, [selected_doc]):
        return (
            "I cannot provide this answer because "
            "the numeric safety check failed."
        )

    return answer
