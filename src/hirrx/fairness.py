
def calculate_representation_ratio(selected_count, pool_count):
    """Calculate selection representation relative to applicant pool."""
    if pool_count == 0:
        return None

    return round(selected_count / pool_count, 3)


def evaluate_fairness(resumes, rankings):
    """
    Compare gender representation in the applicant pool and
    top-10 rankings. Gender is used for auditing only, never scoring.
    """
    genders = sorted({
        resume["gender"] for resume in resumes
    })

    pool_counts = {
        gender: sum(
            1 for resume in resumes
            if resume["gender"] == gender
        )
        for gender in genders
    }

    selected_counts = {
        gender: sum(
            1 for item in rankings
            if item["eligible"] and item["gender"] == gender
        )
        for gender in genders
    }

    total_pool = len(resumes)
    total_selected = sum(selected_counts.values())

    report = []

    for gender in genders:
        pool_count = pool_counts[gender]
        selected_count = selected_counts[gender]

        pool_share = (
            pool_count / total_pool if total_pool else 0
        )

        selected_share = (
            selected_count / total_selected
            if total_selected else 0
        )

        representation_ratio = calculate_representation_ratio(
            selected_share,
            pool_share,
        )

        report.append({
            "group": gender,
            "applicant_count": pool_count,
            "selected_count": selected_count,
            "applicant_share": round(pool_share, 3),
            "selected_share": round(selected_share, 3),
            "representation_ratio": representation_ratio,
        })

    return report


def check_gap_neutrality(resume, job):
    """
    Verify that changing career-gap metadata alone does not
    change the ranking score.
    """
    from copy import deepcopy
    from src.hirrx.ranker import calculate_score

    original = deepcopy(resume)
    modified = deepcopy(resume)

    modified["career_gap_months"] = 36
    modified["career_gap_reason"] = "Maternity leave"

    original_score, _ = calculate_score(original, job)
    modified_score, _ = calculate_score(modified, job)

    return original_score == modified_score
