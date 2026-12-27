def calculate_downtime(hours: float, cost_per_hour: float) -> dict:
    """Calculate total equipment downtime cost."""
    total_cost = round(hours * cost_per_hour, 2)
    return {
        "hours": hours,
        "cost_per_hour": cost_per_hour,
        "total_cost": total_cost,
        "currency": "INR",
    }


def estimate_repair_cost(parts_cost: float, labor_cost: float) -> dict:
    """Estimate total repair expense from parts and labor."""
    total_repair_cost = round(parts_cost + labor_cost, 2)
    return {
        "parts_cost": parts_cost,
        "labor_cost": labor_cost,
        "total_repair_cost": total_repair_cost,
        "currency": "INR",
    }


def generate_summary(report_text: str) -> dict:
    """Generate a concise, deterministic summary of a maintenance report."""
    cleaned = " ".join(report_text.strip().split())
    sentences = [s.strip() for s in cleaned.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    summary = ". ".join(sentences[:2]) + ("." if sentences else "")
    return {
        "summary": summary,
        "original_word_count": len(cleaned.split()),
        "summary_word_count": len(summary.split()),
    }
