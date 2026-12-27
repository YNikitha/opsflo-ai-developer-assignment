# Task 5: Structured Tool Calling & Function Execution

An AI-powered maintenance assistant using **Gemini (`gemini-2.5-flash`)** native function calling, **Pydantic** strict argument validation, programmatic Python execution, and structured JSON audit logging.

---

## Architecture & Workflow

```text
User Request (CLI)
   │
   ▼
llm_handler.py  ──►  Gemini API (gemini-2.5-flash) + Tool Declarations
   │
   ├── (No tool needed) ──► Direct Text Response
   │
   └── (Tool selected)  ──► executor.py
                               │
                               ▼
                           schemas.py (Strict Pydantic Validation)
                               │
                               ▼
                           functions.py (Deterministic Python Execution)
                               │
                               ▼
                           logger.py (logs/execution_logs.json) + Structured Output
