# AI Developer Case Assignment
**Prototype: NEET.info Counsellor Assist and Hirrx Match**

## Overview

This repository contains two Python prototypes:

- **NEET.info Counsellor Assist:** Hybrid retrieval-based question answering for counselling information, including fees, cutoffs, bonds and procedures. Supports source citations, session-year filtering and refusal of unsupported questions.
- **Hirrx Match:** Doctor and faculty resume matching using eligibility rules, weighted scoring, candidate explanations and fairness analysis.

## Technology

Python 3.12+, FastEmbed, multilingual sentence embeddings, BM25, Reciprocal Rank Fusion (RRF), NumPy, Pandas and Pytest.

## Setup

Prerequisites: Python 3.12 or later and internet access for the initial embedding-model download.

```bash
git clone https://github.com/avigithub6/ai-developer-case-assignment.git
cd ai-developer-case-assignment
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

Install and run:

```bash
python -m pip install -r requirements.txt
python main.py
```

The main script generates synthetic data, runs RAG evaluation, performs Hirrx matching, saves reports and executes the test suite.

## Implementation and Results

**NEET.info**
- 25 synthetic counselling documents and 40 evaluation questions (30 answerable, 10 unanswerable).
- Hybrid BM25 and multilingual dense retrieval with RRF and session-year filtering.
- Source citations, unsupported-question refusal and numeric validation.
- Evaluation: Recall@5 **100%**, MRR **1.000**, citation precision **100%**, numeric faithfulness **100%**, refusal accuracy **100%**.

**Hirrx**
- 30 synthetic resumes and 5 job descriptions.
- Mandatory eligibility checks and weighted scoring: qualification 30%, clinical experience 25%, skills 20%, teaching/research 15%, certifications 10%.
- Candidate rankings with two-line explanations and score breakdowns.
- Gender-neutral scoring, career-gap neutrality and a fairness report.
- Generated reports: `reports/hirrx_rankings.csv` and `reports/fairness_report.csv`.

**Testing:** 12 automated tests passed in the latest run.

## What Is Implemented and What Is Stubbed

Implemented: synthetic data generation, hybrid retrieval, RRF, session-year filtering, deterministic answer generation, citation and numeric checks, eligibility rules, weighted ranking, fairness checks and automated tests.

Stubbed or not production-integrated: live LLM inference, official document ingestion, PDF/OCR processing, production APIs, real resume extraction and GPU-based performance testing. Answer generation is deterministic, not an LLM response.

**Evaluation limitation:** All metrics are based on a small synthetic dataset, not production data. The numeric guard checks whether a number appears in cited text, but cannot always verify that it belongs to the requested field. For example, it may accept a hostel fee as a tuition fee if both appear in the same document. This limitation is demonstrated in the evaluation output.

## What I Would Complete in Two More Weeks

1. Add official document ingestion, PDF/OCR and table extraction, with document version validation.
2. Improve multilingual retrieval with domain-reviewed questions, transliteration testing and reranking.
3. Add field-aware numerical validation and stronger citation verification.
4. Integrate and benchmark an on-premises language model.
5. Improve resume extraction, recruiter feedback, fairness evaluation, privacy controls and API security.

## Data and Privacy

All documents, questions, resumes, candidates and job descriptions are synthetic and fictional. No real student or candidate personal data or live production systems are used.

This repository is a technical prototype, not a production-ready counselling or recruitment platform.