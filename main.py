
import subprocess
import sys


def run_step(description, command):
    print(f"\n{'=' * 65}")
    print(description)
    print("=" * 65)

    subprocess.run(
        [sys.executable, *command],
        check=True,
    )


def main():
    print("AI DEVELOPER CASE ASSIGNMENT")
    print("Running NEET.info Counsellor Assist and Hirrx Match")

    # Part 1: Generate synthetic RAG documents and questions.
    run_step(
        "STEP 1: GENERATING RAG EVALUATION DATA",
        ["-m", "src.generate_data"],
    )

    # Part 2: Evaluate RAG.
    run_step(
        "STEP 2: RUNNING RAG EVALUATION",
        ["-m", "src.evaluate"],
    )

    # Part 3: Run Hirrx resume matching.
    run_step(
        "STEP 3: RUNNING HIRRX RESUME MATCHING",
        ["-m", "src.hirrx.run"],
    )

    # Part 4: Run tests.
    run_step(
        "STEP 4: RUNNING PROJECT TESTS",
        ["-m", "pytest", "-q"],
    )

    print("\nALL PROJECT STEPS COMPLETED.")


if __name__ == "__main__":
    main()
