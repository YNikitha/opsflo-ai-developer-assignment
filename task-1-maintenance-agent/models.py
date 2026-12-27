from datetime import datetime, timezone
from typing import Literal
from pydantic import BaseModel, Field

CategoryType = Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
PriorityType = Literal["Low", "Medium", "High"]


class ClassificationResult(BaseModel):
    """Schema enforced on the LLM's structured output."""
    category: CategoryType = Field(
        description="Issue category: Electrical, Mechanical, Sensor, or Unknown."
    )
    priority: PriorityType = Field(
        description="Severity priority: Low, Medium, or High."
    )
    reasoning: str = Field(
        description="Brief one-sentence justification for the category and priority."
    )


class MaintenanceRecord(BaseModel):
    """Full structured record stored in SQLite and exported as JSON."""
    complaint: str
    category: CategoryType
    priority: PriorityType
    reasoning: str
    created_at: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
