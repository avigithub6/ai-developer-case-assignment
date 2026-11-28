from src.rag.answerer import numeric_guard


def sample_document():
    return {
        "doc_id": "FEE_1_2026-27",
        "text": (
            "Annual tuition fee is Rs 1,00,000. "
            "Hostel fee is Rs 50,000."
        ),
    }


def test_correct_cited_number_is_accepted():
    doc = sample_document()
    answer = "Annual tuition fee is Rs 1,00,000 [FEE_1_2026-27]"

    assert numeric_guard(answer, [doc]) is True


def test_unsupported_number_is_rejected():
    doc = sample_document()
    answer = "Annual tuition fee is Rs 9,99,999 [FEE_1_2026-27]"

    assert numeric_guard(answer, [doc]) is False


def test_missing_citation_is_rejected():
    doc = sample_document()
    answer = "Annual tuition fee is Rs 1,00,000"

    assert numeric_guard(answer, [doc]) is False


def test_unknown_document_citation_is_rejected():
    doc = sample_document()
    answer = "Annual tuition fee is Rs 1,00,000 [UNKNOWN_DOC]"

    assert numeric_guard(answer, [doc]) is False


def test_number_from_wrong_field_exposes_guard_limitation():
    doc = sample_document()

    # Rs 50,000 is the hostel fee, not the annual tuition fee.
    wrong_answer = (
        "Annual tuition fee is Rs 50,000 [FEE_1_2026-27]"
    )

    # This passes because the number exists somewhere in the cited text.
    assert numeric_guard(wrong_answer, [doc]) is True