from pydantic import ValidationError
from functions import calculate_downtime, estimate_repair_cost, generate_summary
from schemas import DowntimeInput, RepairCostInput, SummaryInput

TOOL_REGISTRY = {
    "calculate_downtime": {
        "function": calculate_downtime,
        "schema": DowntimeInput,
    },
    "estimate_repair_cost": {
        "function": estimate_repair_cost,
        "schema": RepairCostInput,
    },
    "generate_summary": {
        "function": generate_summary,
        "schema": SummaryInput,
    },
}


def execute_tool(tool_name: str, raw_args: dict) -> dict:
    """Validate arguments against Pydantic schemas and run the requested Python function."""
    if tool_name not in TOOL_REGISTRY:
        return {
            "tool_name": tool_name,
            "status": "error",
            "error": f"Unknown tool '{tool_name}'. Permitted tools: {list(TOOL_REGISTRY.keys())}",
        }

    tool = TOOL_REGISTRY[tool_name]
    schema = tool["schema"]
    func = tool["function"]

    try:
        validated_args = schema(**raw_args)
    except ValidationError as e:
        return {
            "tool_name": tool_name,
            "status": "validation_error",
            "arguments": raw_args,
            "error": e.errors(),
        }

    result = func(**validated_args.model_dump())
    return {
        "tool_name": tool_name,
        "status": "success",
        "arguments": validated_args.model_dump(),
        "result": result,
    }
