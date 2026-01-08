# backend/schemas.py
from pydantic import BaseModel
from typing import List

class StudyBlock(BaseModel):
    focus_area: str
    study_hours: float

class DailyCheckin(BaseModel):
    date: str  # YYYY-MM-DD
    study_blocks: List[StudyBlock]
    mood: int
    fatigue: int
    sleep_hours: float

class WeeklySummaryRequest(BaseModel):
    start_date: str
    end_date: str
