
---

### 5. Root `README.md` (directly inside `opsflo-ai-developer-assignment/`)
```markdown
# OpsFlo AI Developer Intern Assignment

This repository contains my complete implementation for the **OpsFlo AI Developer Intern Technical Assessment**, focusing on reliable agentic workflows, strict schema validation, and deterministic tool execution.

## Selected Tasks
* **Group 1 – Task 1:** Intelligent Maintenance Agent (`task-1-maintenance-agent/`)
* **Group 2 – Task 5:** Structured Tool Calling & Function Execution (`task-5-structured-tool-calling/`)

## Tech Stack
* **Language:** Python 3.10+
* **LLM & SDK:** Google Gemini (`gemini-2.5-flash`) via `google-genai`
* **Validation:** Pydantic v2
* **Database:** SQLite (`sqlite3`)
* **Config:** `python-dotenv`

## Repository Structure
```text
opsflo-ai-developer-assignment/
├── task-1-maintenance-agent/         # AI complaint triage + SQLite persistence
├── task-5-structured-tool-calling/   # LLM function calling + Pydantic guardrails + audit logs
├── documentation/
│   ├── architecture.md
│   ├── assumptions.md
│   ├── tradeoffs.md
│   └── production_improvements.md
├── .gitignore
├── requirements.txt
└── README.md
