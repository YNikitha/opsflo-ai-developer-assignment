import json
from pathlib import Path
from classifier import classify_complaint
from database import init_db, save_record, fetch_all_records

SAMPLE_OUTPUT_PATH = Path(__file__).parent / "sample_outputs" / "sample_output.json"


def save_sample_outputs() -> None:
    """Export all stored SQLite records to sample_outputs/sample_output.json."""
    records = fetch_all_records()
    SAMPLE_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    SAMPLE_OUTPUT_PATH.write_text(json.dumps(records, indent=2), encoding="utf-8")


def main() -> None:
    init_db()
    print("=== OpsFlo Intelligent Maintenance Agent ===")
    print("Type a maintenance complaint, 'history' to view saved records, or 'exit' to quit.\n")

    while True:
        user_input = input("Enter maintenance complaint: ").strip()

        if not user_input:
            print("Please enter a valid complaint.\n")
            continue

        if user_input.lower() in {"exit", "quit"}:
            save_sample_outputs()
            print(f"Saved all records to {SAMPLE_OUTPUT_PATH}. Peace out!")
            break

        if user_input.lower() == "history":
            records = fetch_all_records()
            print(json.dumps(records, indent=2))
            print()
            continue

        try:
            record = classify_complaint(user_input)
            record_id = save_record(record)

            output = {"id": record_id, **record.model_dump()}
            print("\nClassified & Saved to SQLite:")
            print(json.dumps(output, indent=2))
            print()
        except Exception as e:
            print(f"\nError processing complaint: {e}\n")


if __name__ == "__main__":
    main()
