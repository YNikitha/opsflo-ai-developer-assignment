from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

ROOT_ENV = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ROOT_ENV)

MODEL_NAME = "gemini-2.5-flash"

SYSTEM_PROMPT = """You are an OpsFlo industrial maintenance assistant with access to three calculation and reporting tools.
- Only call a tool when the user's request clearly matches its purpose.
- If the user asks an unrelated general question, answer normally without calling any tool.
- If required numbers are missing, ask the user for them instead of guessing."""

TOOL_DECLARATIONS = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="calculate_downtime",
            description="Calculate total equipment downtime cost given downtime hours and cost per hour in INR.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "hours": types.Schema(type=types.Type.NUMBER, description="Downtime duration in hours."),
                    "cost_per_hour": types.Schema(type=types.Type.NUMBER, description="Cost per hour in INR."),
                },
                required=["hours", "cost_per_hour"],
            ),
        ),
        types.FunctionDeclaration(
            name="estimate_repair_cost",
            description="Calculate total equipment repair cost from replacement parts cost and labor cost in INR.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "parts_cost": types.Schema(type=types.Type.NUMBER, description="Cost of parts in INR."),
                    "labor_cost": types.Schema(type=types.Type.NUMBER, description="Cost of labor in INR."),
                },
                required=["parts_cost", "labor_cost"],
            ),
        ),
        types.FunctionDeclaration(
            name="generate_summary",
            description="Generate a concise summary of a maintenance report.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "report_text": types.Schema(type=types.Type.STRING, description="The full maintenance report text."),
                },
                required=["report_text"],
            ),
        ),
    ]
)


def get_llm_decision(user_query: str) -> dict:
    """Ask Gemini to either select a tool with arguments or reply directly."""
    client = genai.Client()

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=user_query,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[TOOL_DECLARATIONS],
            temperature=0.0,
        ),
    )

    if response.function_calls:
        call = response.function_calls[0]
        return {
            "type": "tool_call",
            "tool_name": call.name,
            "arguments": dict(call.args) if call.args else {},
        }

    return {
        "type": "direct_response",
        "text": response.text or "No response generated.",
    }
