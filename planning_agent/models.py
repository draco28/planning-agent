from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Step(BaseModel):
    title: str
    description: str

class Plan(BaseModel):
    title: str
    context: str
    steps: list[Step]
    key_decisions: Optional[list[str]]
    timeline: Optional[list[str]]
    risks: Optional[list[str]]
    summary: str
    version: int
class Version(BaseModel):
    plan: Plan
    version: int
    changes: list[str]
    change_summary: str

class Session(BaseModel):
    id: str
    created_at: datetime
    plan: Plan
    versions: list[Version]
    conversation: list[dict[str, str]]
    user_preferences: list[str]
