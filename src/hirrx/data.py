
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"


def generate_resumes():
    """Generate 30 fictional doctor resumes for testing."""
    names = [
        "Candidate A", "Candidate B", "Candidate C",
        "Candidate D", "Candidate E", "Candidate F",
        "Candidate G", "Candidate H", "Candidate I",
        "Candidate J", "Candidate K", "Candidate L",
        "Candidate M", "Candidate N", "Candidate O",
        "Candidate P", "Candidate Q", "Candidate R",
        "Candidate S", "Candidate T", "Candidate U",
        "Candidate V", "Candidate W", "Candidate X",
        "Candidate Y", "Candidate Z", "Candidate AA",
        "Candidate AB", "Candidate AC", "Candidate AD",
    ]

    qualifications = [
        "MD", "MD", "MS", "MD", "MS",
        "MD", "MD", "MS", "MD", "MD",
    ]

    clinical_skills = [
        ["ICU", "Critical Care", "Ventilator Management"],
        ["Cardiology", "ECG", "Patient Care"],
        ["Surgery", "Emergency Care", "Patient Care"],
        ["ICU", "Critical Care", "Emergency Care"],
        ["Paediatrics", "Patient Care", "Clinical Diagnosis"],
        ["ICU", "Ventilator Management", "Emergency Care"],
        ["Cardiology", "ECG", "Clinical Diagnosis"],
        ["Surgery", "Emergency Care", "ICU"],
        ["ICU", "Critical Care", "Patient Care"],
        ["Paediatrics", "Clinical Diagnosis", "Patient Care"],
    ]

    resumes = []

    for i, name in enumerate(names):
        skills = clinical_skills[i % len(clinical_skills)]

        # Career gaps are separate from clinical experience.
        # They are never deducted from the experience score.
        gap_reason = "Maternity leave" if i in [0, 5, 10, 15, 20] else (
            "Personal leave" if i in [3, 13] else "None"
        )

        resume = {
            "candidate_id": f"DOC_{i + 1:03d}",
            "name": name,
            "gender": "Female" if i % 2 == 0 else "Male",
            "qualification": qualifications[i % len(qualifications)],
            "medical_registration": True,
            "clinical_experience_years": 4 + (i % 10),
            "skills": skills,
            "teaching_years": i % 5,
            "research_publications": i % 4,
            "certifications": (
                ["BLS", "ACLS"] if i % 3 == 0 else ["BLS"]
            ),
            "career_gap_months": 12 if gap_reason != "None" else 0,
            "career_gap_reason": gap_reason,
        }

        resumes.append(resume)

    return resumes


def generate_job_descriptions():
    """Generate five fictional hospital/college job descriptions."""
    return [
        {
            "job_id": "JD_001",
            "title": "Senior ICU Consultant",
            "required_qualification": "MD",
            "minimum_experience": 8,
            "required_skills": [
                "ICU", "Critical Care", "Ventilator Management"
            ],
            "minimum_teaching_years": 0,
            "minimum_publications": 0,
        },
        {
            "job_id": "JD_002",
            "title": "Cardiology Specialist",
            "required_qualification": "MD",
            "minimum_experience": 5,
            "required_skills": [
                "Cardiology", "ECG", "Patient Care"
            ],
            "minimum_teaching_years": 0,
            "minimum_publications": 0,
        },
        {
            "job_id": "JD_003",
            "title": "Surgical Faculty",
            "required_qualification": "MS",
            "minimum_experience": 6,
            "required_skills": [
                "Surgery", "Emergency Care", "Patient Care"
            ],
            "minimum_teaching_years": 2,
            "minimum_publications": 1,
        },
        {
            "job_id": "JD_004",
            "title": "Paediatric Consultant",
            "required_qualification": "MD",
            "minimum_experience": 4,
            "required_skills": [
                "Paediatrics", "Patient Care", "Clinical Diagnosis"
            ],
            "minimum_teaching_years": 0,
            "minimum_publications": 0,
        },
        {
            "job_id": "JD_005",
            "title": "Emergency and Critical Care Doctor",
            "required_qualification": "MD",
            "minimum_experience": 5,
            "required_skills": [
                "ICU", "Emergency Care", "Critical Care"
            ],
            "minimum_teaching_years": 0,
            "minimum_publications": 0,
        },
    ]


def save_data():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    resumes = generate_resumes()
    jobs = generate_job_descriptions()

    with open(DATA_DIR / "resumes.json", "w", encoding="utf-8") as file:
        json.dump(resumes, file, indent=2)

    with open(
        DATA_DIR / "job_descriptions.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(jobs, file, indent=2)

    print(f"Generated {len(resumes)} synthetic resumes.")
    print(f"Generated {len(jobs)} synthetic job descriptions.")


if __name__ == "__main__":
    save_data()
