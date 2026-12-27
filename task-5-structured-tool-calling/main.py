import json
from pathlib import Path
from executor import execute_tool
from llm_handler import get_llm_decision
from logger import log_execution

SAMPLE_OUTPUT_PATH = Path(__file__).parent / "outputs" / "sample_output.json"


def main() -> None:
    session_outputs = []
    print("=== OpsFlo Structured Tool Calling Assistant ===")
    print("Ask to calculate downtime, estimate repair cost, or summarize a report.")
    print("Type 'exit' to quit and save sample outputs.\n")

    while True:
        user_query = input("Enter request: ").strip()

        if not user_query:
            print("Please enter a valid request.\n")
            continue

        if user_query.lower() in {"exit", "quit"}:
            SAMPLE_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
            SAMPLE_OUTPUT_PATH.write_text(json.dumps(session_outputs, indent=2), encoding="utf-8")
            print(f"Saved session outputs to {SAMPLE_OUTPUT_PATH}. Peace out!")
            break

        try:
            decision = get_llm_decision(user_query)

            if decision["type"] == "tool_call":
                execution = execute_tool(decision["tool_name"], decision["arguments"])
                record = {
                    "user_query": user_query,
                    "selected_tool": decision["tool_name"],
                    "arguments": decision["arguments"],
                    "status": execution["status"],
                    "final_result": execution.get("result") or execution.get("error"),
                }
            else:
                record = {
                    "user_query": user_query,
                    "selected_tool": None,
                    "arguments": None,
                    "status": "no_tool_called",
                    "final_result": decision["text"],
                }

            log_execution(record)
            session_outputs.append(record)

            print("\nStructured Output:")
            print(json.dumps(record, indent=2))
            print()

        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    main()
