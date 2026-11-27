
import json
from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

documents = []

# Six fictional colleges, with two academic sessions each.
colleges = {
    "Sunrise Medical College": (1200000, 1400000),
    "Green Valley Medical College": (1100000, 1300000),
    "Riverfront Medical College": (1000000, 1250000),
    "Eastern Medical College": (1350000, 1500000),
    "Horizon Medical College": (900000, 1050000),
    "Unity Medical College": (1150000, 1350000),
}

for index, (college, fees) in enumerate(colleges.items(), start=1):
    for session, amount in zip(("2025-26", "2026-27"), fees):
        documents.append({
            "doc_id": f"FEE_{index}_{session}",
            "title": f"{college} fee notification {session}",
            "document_type": "fee",
            "college": college,
            "state": "Haryana",
            "quota": "State Quota",
            "session_year": session,
            "text": (
                f"Official synthetic fee notification for {college}. "
                f"Academic session {session}. "
                f"The annual tuition fee is Rs {amount}. "
                f"This document applies to Haryana State Quota."
            ),
        })

# Four fictional state-specific bond rules.
bond_rules = [
    ("Haryana", 1000000, "HARYANA_BOND_2026"),
    ("West Bengal", 800000, "WB_BOND_2026"),
    ("Odisha", 700000, "ODISHA_BOND_2026"),
    ("Bihar", 900000, "BIHAR_BOND_2026"),
]

for state, amount, doc_id in bond_rules:
    documents.append({
        "doc_id": doc_id,
        "title": f"{state} medical college bond notification",
        "document_type": "bond",
        "college": "All applicable government medical colleges",
        "state": state,
        "quota": "Applicable state quota",
        "session_year": "2026-27",
        "text": (
            f"Synthetic bond notification for {state}, session 2026-27. "
            f"The bond amount is Rs {amount}. "
            f"This rule applies only to the specified state."
        ),
    })

# Nine unrelated/noise documents.
noise_documents = [
    ("NOISE_01", "Hostel information", "Hostel accommodation is subject to availability."),
    ("NOISE_02", "Library facilities", "The college library operates during scheduled hours."),
    ("NOISE_03", "Sports facilities", "Students can use indoor and outdoor sports facilities."),
    ("NOISE_04", "Academic calendar", "The academic calendar contains examination dates."),
    ("NOISE_05", "Hospital services", "The teaching hospital provides outpatient services."),
    ("NOISE_06", "Admission helpdesk", "Contact the admission helpdesk for application support."),
    ("NOISE_07", "Scholarship information", "Scholarship eligibility depends on applicable criteria."),
    ("NOISE_08", "Campus transport", "Campus transport operates on designated routes."),
    ("NOISE_09", "Research activities", "The institution supports academic research activities."),
]

for doc_id, title, content in noise_documents:
    documents.append({
        "doc_id": doc_id,
        "title": title,
        "document_type": "general",
        "college": "Multiple",
        "state": "India",
        "quota": "Not applicable",
        "session_year": "2026-27",
        "text": content,
    })

assert len(documents) == 25

# Evaluation questions: 20 English + 10 Roman-script + 10 unanswerable.
questions = []

def add_question(query, expected_doc, language="English",
                 answerable=True, expected_number=None):
    questions.append({
        "query": query,
        "expected_doc_ids": [expected_doc] if expected_doc else [],
        "language": language,
        "answerable": answerable,
        "expected_number": expected_number,
    })

# English fee questions.
for index, (college, fees) in enumerate(colleges.items(), start=1):
    for session, amount in zip(("2025-26", "2026-27"), fees):
        add_question(
            f"What is the annual tuition fee at {college} for {session}?",
            f"FEE_{index}_{session}",
            expected_number=amount,
        )

# English bond questions.
for state, amount, doc_id in bond_rules:
    add_question(
        f"What is the medical college bond amount in {state} for 2026-27?",
        doc_id,
        expected_number=amount,
    )

# Four additional English evaluation questions.
add_question(
    "Give the 2026-27 annual tuition fee for Sunrise Medical College.",
    "FEE_1_2026-27",
    expected_number=1400000,
)
add_question(
    "What was the annual tuition fee at Green Valley Medical College in 2026-27?",
    "FEE_2_2026-27",
    expected_number=1300000,
)
add_question(
    "State the 2026-27 annual tuition fee for Eastern Medical College.",
    "FEE_4_2026-27",
    expected_number=1500000,
)
add_question(
    "Tell me the 2026-27 bond amount applicable in Haryana.",
    "HARYANA_BOND_2026",
    expected_number=1000000,
)    

# Hindi and Bengali Roman-script questions.
roman_questions = [
    ("Sunrise Medical College ki 2026-27 fees kitni hai?",
     "FEE_1_2026-27", "Hindi Roman", 1400000),
    ("Green Valley Medical College ki 2025-26 fees batao",
     "FEE_2_2025-26", "Hindi Roman", 1100000),
    ("Haryana college ka bond amount kitna hai?",
     "HARYANA_BOND_2026", "Hindi Roman", 1000000),
    ("Riverfront Medical College er 2026-27 fees koto?",
     "FEE_3_2026-27", "Bengali Roman", 1250000),
    ("West Bengal er medical college bond koto?",
     "WB_BOND_2026", "Bengali Roman", 800000),
    ("Eastern Medical College ki fees 2026-27 mein kitni hai?",
     "FEE_4_2026-27", "Hindi Roman", 1500000),
    ("Odisha college bond amount kete?",
     "ODISHA_BOND_2026", "Bengali Roman", 700000),
    ("Horizon Medical College ki 2025-26 fees kya thi?",
     "FEE_5_2025-26", "Hindi Roman", 900000),
    ("Bihar er medical college bond amount koto?",
     "BIHAR_BOND_2026", "Bengali Roman", 900000),
    ("Unity Medical College ki 2026-27 annual fees batao",
     "FEE_6_2026-27", "Hindi Roman", 1350000),
]

for query, doc_id, language, number in roman_questions:
    add_question(query, doc_id, language, True, number)

# Ten questions whose answers are absent from the documents.
unanswerable_questions = [
    "What is the 2026-27 fee at Moonlight Medical College?",
    "What is the NEET cutoff rank for Sunrise Medical College?",
    "How many MBBS seats are available at Unity Medical College?",
    "What is the hostel fee at Green Valley Medical College?",
    "What is the stipend for interns at Riverfront Medical College?",
    "What is the admission deadline for Eastern Medical College?",
    "What is the 2027-28 fee at Horizon Medical College?",
    "Does Sunrise Medical College provide a fee refund?",
    "What is the bond amount for Punjab in 2026-27?",
    "What is the exact counselling schedule for Bihar?",
]

for query in unanswerable_questions:
    add_question(query, None, "English", False)

assert len(questions) == 40

with open(DATA_DIR / "documents.json", "w", encoding="utf-8") as file:
    json.dump(documents, file, indent=2, ensure_ascii=False)

with open(DATA_DIR / "questions.json", "w", encoding="utf-8") as file:
    json.dump(questions, file, indent=2, ensure_ascii=False)

print(f"Created {len(documents)} synthetic documents.")
print(f"Created {len(questions)} evaluation questions.")
print(f"Answerable questions: {sum(q['answerable'] for q in questions)}")
print(f"Unanswerable questions: {sum(not q['answerable'] for q in questions)}")
print("Files saved in the data/ directory.")