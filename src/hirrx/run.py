
import json
from pathlib import Path

import pandas as pd

from src.hirrx.data import save_data
from src.hirrx.ranker import rank_candidates
from src.hirrx.fairness import evaluate_fairness


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"


def run_hirrx():
    save_data()
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    with open(DATA_DIR / "resumes.json", encoding="utf-8") as file:
        resumes = json.load(file)

    with open(
        DATA_DIR / "job_descriptions.json",
        encoding="utf-8",
    ) as file:
        jobs = json.load(file)

    all_rankings = []
    fairness_reports = []

    for job in jobs:
        rankings = rank_candidates(resumes, job, top_n=10)
        all_rankings.extend(rankings)

        fairness = evaluate_fairness(resumes, rankings)

        for row in fairness:
            row["job_id"] = job["job_id"]
            row["job_title"] = job["title"]

        fairness_reports.extend(fairness)

        print(f"\nJob: {job['title']}")
        print("-" * 60)

        for item in rankings:
            if item["eligible"]:
                print(
                    f"Rank {item['rank']}: "
                    f"{item['candidate_name']} | "
                    f"Score: {item['score']}"
                )
                print(f"  {item['explanation']}")

    ranking_df = pd.DataFrame(all_rankings)
    fairness_df = pd.DataFrame(fairness_reports)

    ranking_df.to_csv(
        REPORT_DIR / "hirrx_rankings.csv",
        index=False,
    )

    fairness_df.to_csv(
        REPORT_DIR / "fairness_report.csv",
        index=False,
    )

    print("\nHirrx execution completed.")
    print(f"Total resumes: {len(resumes)}")
    print(f"Total job descriptions: {len(jobs)}")
    print(f"Ranking records: {len(ranking_df)}")
    print(f"Reports saved in: {REPORT_DIR}")


if __name__ == "__main__":
    run_hirrx()
