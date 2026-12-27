# Production Improvements

## Task 1 – Intelligent Maintenance Agent
* **Multi-Label Classification & Confidence Scores:** Allow complex incidents (e.g., overheating caused by a seized bearing) to carry primary and secondary tags with confidence thresholds.
* **Database Upgrade:** Migrate from SQLite to PostgreSQL with connection pooling, indexing on `priority`/`created_at`, and role-based access control.
* **Human-in-the-Loop Escalation:** Route `High` priority safety hazards automatically to Slack/SMS/PagerDuty with supervisor sign-off.
* **Resilience & Fallbacks:** Add exponential-backoff retries, request timeouts, and a lightweight rule-based fallback classifier if the LLM API is unavailable.

## Task 5 – Structured Tool Calling
* **Multi-Step Agent Loop:** Feed tool execution results back into the LLM so it can synthesize a conversational final answer or chain multiple tools (e.g., calculate downtime + repair cost in one prompt).
* **Centralized Observability:** Replace local JSON file logging with structured logging (e.g., OpenTelemetry / ELK stack) with trace IDs, latency metrics, and token usage tracking.
* **Automated Unit & Integration Tests:** Add a `pytest` suite mocking LLM responses to test schema validation failures, unknown tool names, and edge cases in CI/CD.
* **Authentication & RBAC:** Restrict sensitive tools (e.g., financial or database write tools) behind user permissions and rate limits.
