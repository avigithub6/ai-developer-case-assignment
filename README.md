# AI Developer Case Assignment

**Prototype: NEET.info Counsellor Assist and Hirrx Match**

## 1. Project Overview

This repository contains a prototype for two AI-powered products designed for the CGPRR group.

### NEET.info Counsellor Assist

A retrieval-based question-answering prototype for medical counselling information, including:

- College fees and deposits
- Cutoffs and seat matrices
- Bond requirements
- Counselling rules and procedures
- Source-based answers with citations
- Refusal when reliable supporting information is unavailable

The system uses hybrid retrieval and a numeric validation guard to reduce unsupported numerical claims.

### Hirrx Match

A prototype for matching doctor and faculty resumes against job descriptions.

It includes:

- Candidate eligibility checks
- Weighted candidate scoring
- Skill and experience matching
- Ranking outputs
- Fairness checks for gender representation
- Neutral treatment of career gaps

## 2. Technology Stack

- Python 3.12+
- FastEmbed
- Multilingual sentence embeddings
- BM25
- Reciprocal Rank Fusion (RRF)
- NumPy
- Pandas
- Pytest

## 3. Project Structure

```text
ai-developer-case-assignment/
│
├── data/
│   ├── documents.json
│   ├── questions.json
│   ├── resumes.json
│   └── job_descriptions.json
│
├── reports/
│   ├── hirrx_rankings.csv
│   └── fairness_report.csv
│
├── src/
│   ├── rag/
│   │   ├── retriever.py
│   │   └── answerer.py
│   │
│   ├── hirrx/
│   │   ├── data.py
│   │   ├── ranker.py
│   │   ├── fairness.py
│   │   └── run.py
│   │
│   ├── generate_data.py
│   └── evaluate.py
│
├── tests/
│   └── test_hirrx.py
│
├── main.py
├── test_answerer.py
├── test_retriever.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 4. Setup and Installation

**Prerequisites:** Python 3.12 or later and an internet connection for the initial embedding-model download.

### Clone the repository

```bash
git clone https://github.com/avigithub6/ai-developer-case-assignment.git
cd ai-developer-case-assignment
```

### Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## 5. Run the Project

Run the complete workflow using one command:

```powershell
python main.py
```

The main script executes the following steps:

1. Generates synthetic counselling documents and evaluation questions.
2. Runs the NEET.info RAG evaluation.
3. Generates synthetic resumes and job descriptions.
4. Runs Hirrx candidate ranking and fairness checks.
5. Executes the automated test suite.

## 6. NEET.info Retrieval and Evaluation

The retrieval pipeline combines:

- BM25 keyword retrieval
- Multilingual dense-vector retrieval
- Reciprocal Rank Fusion
- Session-year filtering

The answer-generation component uses retrieved evidence, source citations and numeric validation. It refuses unsupported questions rather than inventing information.

### Prototype Evaluation Results

| Metric | Result |
|---|---:|
| Recall@5 | 100% |
| Mean Reciprocal Rank | 1.000 |
| Citation Precision | 100% |
| Numeric Faithfulness | 100% |
| Refusal Accuracy | 100% |
| Total Evaluation Questions | 40 |

**Important:** These results are from 40 synthetic evaluation questions. They are prototype results, not production performance guarantees. Numeric validation checks whether numbers occur in cited source text; it does not independently establish that each number is associated with the correct field.

## 7. Hirrx Match

The Hirrx prototype evaluates candidates against job descriptions using eligibility rules and weighted scoring.

### Scoring Weights

| Criterion | Weight |
|---|---:|
| Qualification | 30% |
| Clinical Experience | 25% |
| Skills | 20% |
| Teaching and Research | 15% |
| Certifications | 10% |
| **Total** | **100%** |

Mandatory eligibility requirements are checked separately.

Gender and career-gap duration are not used as ranking-score inputs. Career gaps are not automatically penalised.

### Generated Reports

- `reports/hirrx_rankings.csv`
- `reports/fairness_report.csv`

## 8. Automated Tests

Run the tests independently:

```powershell
python -m pytest -q
```

The current prototype test suite contains seven automated tests covering:

- Synthetic data generation
- Eligibility checks
- Score validation
- Gender-neutral scoring
- Career-gap neutrality
- Ranking output
- Ineligible candidate handling

**Current result:** 7 tests passed.

## 9. Limitations and Future Improvements

This is a prototype built with synthetic data. It is not a production-ready counselling or recruitment platform.

Potential next steps include:

- Ingesting and validating official counselling documents.
- Improving multilingual and transliterated-query retrieval.
- Adding PDF parsing, OCR and table extraction.
- Integrating an on-premises language model.
- Expanding evaluation with domain-expert-reviewed questions.
- Testing latency, concurrency and GPU resource usage.
- Supporting real resume extraction and recruiter feedback.
- Conducting broader fairness and privacy assessments.
- Adding secure APIs, role-based access and audit logging.

## 10. Data and Privacy Disclaimer

All documents, evaluation questions, resumes, candidates and job descriptions generated by this prototype are fictional and synthetic.

No real candidate or student personal data is included. The prototype does not connect to live counselling databases, hospital systems or external production services.

## 11. Author

**AI Developer Case Assignment**

Developed as a technical prototype demonstrating retrieval-augmented question answering, evidence validation, candidate ranking, explainability and fairness-aware evaluation.