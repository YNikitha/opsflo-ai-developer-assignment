import json
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path(__file__).parent / "logs" / "execution_logs.json"


def log_execution(entry: dict) -> None:
    """Append a structured execution log entry to logs/execution_logs.json."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    logs = []
    if LOG_PATH.exists():
        try:
            logs = json.loads(LOG_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            logs = []

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        **entry,
    }
    logs.append(record)
    LOG_PATH.write_text(json.dumps(logs, indent=2), encoding="utf-8")
