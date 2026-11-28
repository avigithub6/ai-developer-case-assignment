def check_eligibility(resume, job):
    """Check mandatory requirements before ranking."""
    reasons = []

    if not resume.get("medical_registration", False):
        reasons.append("Medical registration missing")

    if resume.get("qualification") != job["required_qualification"]:
        reasons.append("Required qualification not met")

    if (
        resume.get("clinical_experience_years", 0)
        < job["minimum_experience"]
    ):
        reasons.append("Minimum clinical experience not met")

    return len(reasons) == 0, reasons


def calculate_score(resume, job):
    """
    Calculate a transparent weighted score.

    Qualification: 30%
    Clinical experience: 25%
    Skills: 20%
    Teaching/research: 15%
    Additional certifications: 10%

    Gender and career gaps are not scoring features.
    """
    qualification_score = 30.0

    minimum_experience = max(job["minimum_experience"], 1)
    experience_score = min(
        resume["clinical_experience_years"] / minimum_experience,
        1.0,
    ) * 25

    required_skills = set(job["required_skills"])
    candidate_skills = set(resume.get("skills", []))

    if required_skills:
        skill_score = (
            len(required_skills.intersection(candidate_skills))
            / len(required_skills)
        ) * 20
    else:
        skill_score = 20.0

    teaching_required = job["minimum_teaching_years"]
    teaching_years = resume.get("teaching_years", 0)

    teaching_score = (
        min(teaching_years / teaching_required, 1.0) * 7.5
        if teaching_required > 0
        else 7.5
    )

    publications_required = job["minimum_publications"]
    publications = resume.get("research_publications", 0)

    research_score = (
        min(publications / publications_required, 1.0) * 7.5
        if publications_required > 0
        else 7.5
    )

    certification_score = min(
        len(resume.get("certifications", [])) / 2,
        1.0,
    ) * 10

    total = (
        qualification_score
        + experience_score
        + skill_score
        + teaching_score
        + research_score
        + certification_score
    )

    return round(total, 2), {
        "qualification": round(qualification_score, 2),
        "experience": round(experience_score, 2),
        "skills": round(skill_score, 2),
        "teaching_research": round(
            teaching_score + research_score, 2
        ),
        "certifications": round(certification_score, 2),
    }


def create_explanation(resume, job, score_breakdown):
    """Create a two-line evidence-based ranking explanation."""
    required = set(job["required_skills"])
    candidate_skills = set(resume.get("skills", []))

    matched = required.intersection(candidate_skills)
    missing = required.difference(candidate_skills)

    skill_details = (
        "Missing skills: " + ", ".join(sorted(missing))
        if missing
        else "All required skills are present"
    )

    line_one = (
        f"Clinical experience: "
        f"{resume['clinical_experience_years']} years; "
        f"matched skills: {len(matched)}/{len(required)}. "
        f"{skill_details}."
    )

    line_two = (
        f"Score breakdown: qualification "
        f"{score_breakdown['qualification']:.1f}/30, "
        f"experience {score_breakdown['experience']:.1f}/25, "
        f"skills {score_breakdown['skills']:.1f}/20, "
        f"teaching/research "
        f"{score_breakdown['teaching_research']:.1f}/15, "
        f"certifications "
        f"{score_breakdown['certifications']:.1f}/10."
    )

    return f"{line_one}\n{line_two}"


def rank_candidates(resumes, job, top_n=10):
    """Rank candidates while keeping ineligible applicants separate."""
    results = []

    for resume in resumes:
        eligible, reasons = check_eligibility(resume, job)
        score, breakdown = calculate_score(resume, job)

        results.append({
            "candidate_id": resume["candidate_id"],
            "candidate_name": resume["name"],
            "job_id": job["job_id"],
            "job_title": job["title"],
            "eligible": eligible,
            "eligibility_reasons": "; ".join(reasons),
            "score": score,
            "score_breakdown": breakdown,
            "explanation": create_explanation(
                resume, job, breakdown
            ),
            "gender": resume["gender"],
            "career_gap_reason": resume["career_gap_reason"],
        })

    results.sort(
        key=lambda item: (item["eligible"], item["score"]),
        reverse=True,
    )

    eligible_results = [
        item for item in results if item["eligible"]
    ]

    for position, item in enumerate(eligible_results, start=1):
        item["rank"] = position

    for item in results:
        if not item["eligible"]:
            item["rank"] = None

    return results[:top_n]