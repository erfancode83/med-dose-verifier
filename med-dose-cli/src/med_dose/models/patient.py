from pydantic import BaseModel
from typing import Optional

class PatientContext(BaseModel):
    age_years: float
    weight_kg: float
    gender: str = "male"  # male یا female
    serum_creatinine: Optional[float] = None
    
    def estimated_crcl(self) -> Optional[float]:
        """محاسبه CrCl با فرمول Cockcroft-Gault"""
        if self.serum_creatinine is None:
            return None
        
        base = ((140 - self.age_years) * self.weight_kg) / (72 * self.serum_creatinine)
        
        if self.gender == "female":
            base = base * 0.85
        
        return round(base, 1)