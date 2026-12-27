# Technical Trade-offs

| Decision | Alternative Considered | Why This Was Chosen |
| :--- | :--- | :--- |
| **Gemini API (`gemini-2.5-flash`)** | Rule-based keyword matching | Handles varied natural-language descriptions and subtle safety hazards without brittle `if/else` maintenance. |
| **Strict Pydantic Schemas** | Raw `json.loads()` | Guarantees type safety, enum enforcement, and value bounds (`ge=0`) before data touches SQLite or Python tools. |
| **SQLite (`sqlite3`)** | PostgreSQL / MySQL | Zero-config, built into Python's standard library, and ideal for portable local evaluation. |
| **Native `google-genai` SDK** | LangChain abstractions | Fewer dependency conflicts, cleaner debugging, and direct control over `response_schema` and `FunctionDeclaration`. |
| **Deterministic Extractive Summary** | Second LLM call for summarization | Predictable, fast, zero extra API latency/cost, and clearly demonstrates programmatic Python execution in Task 5. |
| **Explicit `TOOL_REGISTRY` Dict** | Dynamic `eval()` / `getattr()` | Eliminates arbitrary code execution risks by restricting invocation to pre-approved functions. |
