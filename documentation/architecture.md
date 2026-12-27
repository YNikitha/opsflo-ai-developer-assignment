# System Architecture

## Task 1: Intelligent Maintenance Agent

```mermaid
flowchart LR
    A[User CLI Input] --> B[classifier.py<br/>Gemini 2.5 Flash]
    B --> C[models.py<br/>Pydantic Schema Validation]
    C --> D[database.py<br/>SQLite maintenance.db]
    D --> E[Structured JSON Output<br/>& sample_output.json]
