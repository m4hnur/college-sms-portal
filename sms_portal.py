import csv
import hashlib
from pathlib import Path

PASS_THRESHOLD = 50.0
MIN_SCORE = 0.0
MAX_SCORE = 100.0

USER_DB = {
    "admin": hashlib.sha256("admin123".encode()).hexdigest(),
    "staff": hashlib.sha256("staff123".encode()).hexdigest(),
}


def authenticate(username: str, password: str) -> bool:
    """Verify user credentials against SHA-256 hashed passwords."""
    hashed_input = hashlib.sha256(password.encode()).hexdigest()
    return USER_DB.get(username.strip()) == hashed_input


def load_records(filepath: str) -> list[dict]:
    """Load and validate student records from a CSV file."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Dataset '{filepath}' not found.")

    records = []
    with path.open(mode="r", encoding="utf-8", newline="") as file:
        for row_num, row in enumerate(csv.DictReader(file), start=2):
            try:
                student_id = (row["student_id"] or "").strip()
                full_name = (row["full_name"] or "").strip()
                module = (row["module"] or "").strip()
                score = float(row["score"])

                if not student_id or not full_name:
                    raise ValueError("Student ID and name cannot be empty.")
                if not MIN_SCORE <= score <= MAX_SCORE:
                    raise ValueError(
                        f"Score {score} out of range ({MIN_SCORE}-{MAX_SCORE})."
                    )

                result = "Pass" if score >= PASS_THRESHOLD else "Fail"
                records.append({
                    "student_id": student_id,
                    "full_name": full_name,
                    "module": module,
                    "score": score,
                    "result": result,
                })
            except (ValueError, KeyError, AttributeError) as err:
                print(f"Warning (Row {row_num}): Skipped invalid row ({err}).")
    return records


def find_student(records: list[dict], student_id: str) -> dict | None:
    """Find and return a single student record by student_id."""
    target = student_id.strip().upper()
    for record in records:
        if record["student_id"].upper() == target:
            return record
    return None


def calculate_summary(records: list[dict]) -> dict:
    """Compute cohort total, average, highest, lowest, and pass/fail counts."""
    total = len(records)
    if total == 0:
        return {
            "total": 0,
            "average": 0.0,
            "highest": 0.0,
            "lowest": 0.0,
            "passed": 0,
            "failed": 0,
        }

    scores = [record["score"] for record in records]
    passed = sum(1 for record in records if record["result"] == "Pass")
    return {
        "total": total,
        "average": round(sum(scores) / total, 2),
        "highest": max(scores),
        "lowest": min(scores),
        "passed": passed,
        "failed": total - passed,
    }


def main() -> None:
    """Run the College Student Management System CLI."""
    print("=== COLLEGE STUDENT MANAGEMENT SYSTEM ===")
    username = input("Username (admin/staff): ")
    password = input("Password: ")

    if not authenticate(username, password):
        print("Error: Invalid credentials.")
        return

    print(f"\nLogin successful. Welcome, {username}!")
    try:
        records = load_records("grades_2026.csv")
    except FileNotFoundError as err:
        print(f"Error: {err}")
        return

    while True:
        print("\n1. View All Student Records")
        print("2. Search Student by ID")
        print("3. View Class Summary")
        print("4. Exit")
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            for r in records:
                print(
                    f"{r['student_id']:<8} {r['full_name']:<18} "
                    f"{r['module']:<16} {r['score']:<6.1f} {r['result']}"
                )
        elif choice == "2":
            sid = input("Enter Student ID (e.g., D201): ")
            student = find_student(records, sid)
            if student:
                print(student)
            else:
                print("Student not found.")
        elif choice == "3":
            s = calculate_summary(records)
            print("\n--- COHORT SUMMARY ---")
            print(f"Total Students : {s['total']}")
            print(f"Average Score  : {s['average']:.2f}")
            print(f"Highest Score  : {s['highest']:.1f}")
            print(f"Lowest Score   : {s['lowest']:.1f}")
            print(f"Passed         : {s['passed']}")
            print(f"Failed         : {s['failed']}")
            print("----------------------")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    main()
