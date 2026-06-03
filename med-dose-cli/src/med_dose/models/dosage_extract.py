from pydantic import BaseModel
from typing import Optional

class DosageExtract(BaseModel):
    """خروجی استاندارد از LLM"""
    dose_mg_per_kg: Optional[float] = None
    max_single_dose_mg: Optional[float] = None
    frequency_hours: Optional[int] = None
    confidence: float = 0.0