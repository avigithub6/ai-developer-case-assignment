
from src.hirrx.data import (
    generate_resumes,
    generate_job_descriptions,
)
from src.hirrx.ranker import (
    calculate_score,
    check_eligibility,
    rank_candidates,
)
from src.hirrx.fairness import check_gap_neutrality


def test_synthetic_data_counts():
    assert len(generate_resumes()) == 30
    assert len(generate_job_descriptions()) == 5


def test_mandatory_eligibility():
    resumes = generate_resumes()
    jobs = generate_job_descriptions()

    eligible, reasons = check_eligibility(resumes[0], jobs[0])

    assert isinstance(eligible, bool)
    assert isinstance(reasons, list)


def test_score_is_between_zero_and_one_hundred():
    resume = generate_resumes()[0]
    job = generate_job_descriptions()[0]

    score, breakdown = calculate_score(resume, job)

    assert 0 <= score <= 100
    assert sum(breakdown.values()) <= 100


def test_gender_does_not_change_score():
    resume = generate_resumes()[0]
    job = generate_job_descriptions()[0]

    original_score, _ = calculate_score(resume, job)

    modified = resume.copy()
    modified["gender"] = "Male" if resume["gender"] == "Female" else "Female"

    modified_score, _ = calculate_score(modified, job)

    assert original_score == modified_score


def test_career_gap_does_not_change_score():
    resume = generate_resumes()[0]
    job = generate_job_descriptions()[0]

    assert check_gap_neutrality(resume, job)


def test_ranker_returns_requested_candidates():
    resumes = generate_resumes()
    job = generate_job_descriptions()[0]

    rankings = rank_candidates(resumes, job, top_n=10)

    assert len(rankings) == 10
    assert all("score" in item for item in rankings)


def test_ineligible_candidates_do_not_get_a_rank():
    resumes = generate_resumes()
    job = generate_job_descriptions()[0]

    resume = resumes[0].copy()
    resume["medical_registration"] = False

    eligible, reasons = check_eligibility(resume, job)

    assert eligible is False
    assert "Medical registration missing" in reasons
