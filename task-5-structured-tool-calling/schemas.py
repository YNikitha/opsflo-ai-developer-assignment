from pydantic import BaseModel, Field


class DowntimeInput(BaseModel):
    hours: float = Field(ge=0, description="Equipment downtime duration in hours (must be >= 0).")
    cost_per_hour: float = Field(ge=0, description="Cost per hour of downtime in INR (must be >= 0).")


class RepairCostInput(BaseModel):
    parts_cost: float = Field(ge=0, description="Cost of replacement parts in INR (must be >= 0).")
    labor_cost: float = Field(ge=0, description="Cost of maintenance labor in INR (must be >= 0).")


class SummaryInput(BaseModel):
    report_text: str = Field(min_length=10, description="Maintenance report text to summarize.")
