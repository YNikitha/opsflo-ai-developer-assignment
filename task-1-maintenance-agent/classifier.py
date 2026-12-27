from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

from models import ClassificationResult, MaintenanceRecord
from prompt import SYSTEM_PROMPT, build_user_prompt

# Load GEMINI_API_KEY from the root .env file
ROOT_ENV = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ROOT_ENV)

MODEL_NAME = "gemini-2.5-flash"


def classify_complaint(complaint: str) -> MaintenanceRecord:
    """Send a maintenance complaint to Gemini and return a validated MaintenanceRecord."""
    if not complaint or not complaint.strip():
        raise ValueError("Complaint cannot be empty.")

    client = genai.Client()

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=build_user_prompt(complaint.strip()),
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=ClassificationResult,
            temperature=0.1,
        ),
    )

    # Strictly validate the LLM's JSON against our Pydantic schema
    result = ClassificationResult.model_validate_json(response.text)

    return MaintenanceRecord(
        complaint=complaint.strip(),
        category=result.category,
        priority=result.priority,
        reasoning=result.reasoning,
    )
