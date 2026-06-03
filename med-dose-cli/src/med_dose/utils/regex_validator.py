import re

def validate_with_regex(text: str) -> dict:
    result = {
        "dose_mg_per_kg": None,
        "max_single_dose_mg": None,
        "frequency_hours": None
    }
    
    pattern1 = r'(\d+(?:\.\d+)?)\s*(?:mg/kg).*?every\s*(\d+(?:\.\d+)?)\s*hour'
    match = re.search(pattern1, text, re.IGNORECASE)
    if match:
        result["dose_mg_per_kg"] = float(match.group(1))
        result["frequency_hours"] = int(float(match.group(2)))
    
    pattern2 = r'max(?:imum)?\s*(?:single)?\s*dose\s*(?:of)?\s*(\d+(?:\.\d+)?)\s*(?:mg)'
    match = re.search(pattern2, text, re.IGNORECASE)
    if match:
        result["max_single_dose_mg"] = float(match.group(1))
    
    return result