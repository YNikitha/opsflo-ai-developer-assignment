# Assumptions

## Task 1 – Intelligent Maintenance Agent
* **Closed Taxonomy:** All maintenance complaints map to one of four strict categories (`Electrical`, `Mechanical`, `Sensor`, `Unknown`) and three priorities (`Low`, `Medium`, `High`).
* **Single-Label Triage:** When a complaint involves overlapping issues (e.g., coolant dripping onto an open electrical junction box), the agent prioritizes the highest immediate safety hazard (`Electrical` + `High`).
* **Local Persistence:** SQLite is sufficient for demonstrating structured persistence and queryability in a single-user local environment.
* **Language:** Complaints are submitted in English via a CLI interface.

## Task 5 – Structured Tool Calling
* **Deterministic Execution:** The LLM is strictly responsible for intent recognition, tool selection, and argument extraction; all arithmetic and text processing execute in deterministic Python functions.
* **Currency & Units:** All financial calculations (`calculate_downtime`, `estimate_repair_cost`) operate in INR (`₹`), and durations are in hours.
* **Input Validity:** Negative hours, negative costs, or trivially short maintenance reports (<10 characters) are invalid and must be blocked before execution.
* **Single-Turn Tooling:** Each user prompt maps to at most one tool call or a direct text response.
