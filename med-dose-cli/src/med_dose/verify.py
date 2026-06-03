from .models.patient import PatientContext
from .models.dosage_extract import DosageExtract
from .utils.fda_client import fetch_drug_label
from .utils.llm_extractor import extract_dosage_with_llm
from .utils.regex_validator import validate_with_regex

def verify_dose(drug_name: str, prescribed_dose: float, patient: PatientContext, indication: str) -> dict:
    """Verify if the prescribed medication dose is correct"""
    
    # 1. Get text from FDA
    fda_text = fetch_drug_label(drug_name)
    if not fda_text:
        return {
            "status": "error",
            "message": f"Drug {drug_name} not found in FDA database"
        }
    
    # 2. Extract with LLM
    llm_result = extract_dosage_with_llm(fda_text, drug_name, indication)
    
    # 3. Validate with Regex
    regex_result = validate_with_regex(fda_text)
    
    # 4. Select best result
    dose_per_kg = llm_result.get("dose_mg_per_kg") or regex_result.get("dose_mg_per_kg")
    frequency = llm_result.get("frequency_hours") or regex_result.get("frequency_hours")
    
    if not dose_per_kg:
        return {
            "status": "error",
            "message": "Unable to extract standard dosage from FDA text"
        }
    
    # 5. Calculate standard dose based on weight
    standard_dose = patient.weight_kg * dose_per_kg
    
    # 6. Apply maximum dose limit
    max_dose = regex_result.get("max_single_dose_mg")
    if max_dose and standard_dose > max_dose:
        standard_dose = max_dose
    
    # 7. Round to nearest 25mg (clinical rounding)
    standard_dose = round(standard_dose / 25) * 25
    
    # 8. Compare with prescribed dose
    tolerance = 0.1  # 10% tolerance allowed
    lower_bound = standard_dose * (1 - tolerance)
    upper_bound = standard_dose * (1 + tolerance)
    
    if lower_bound <= prescribed_dose <= upper_bound:
        status = "correct"
        message = f"✅ Prescribed dose ({prescribed_dose} mg) is correct."
    elif prescribed_dose < lower_bound:
        status = "low"
        message = f"""⚠️ Prescribed dose ({prescribed_dose} mg) is lower than the standard dose.

Correct dose should be: {standard_dose:.0f} mg every {frequency or 12} hours"""
    else:
        status = "high"
        message = f"""🚨 Prescribed dose ({prescribed_dose} mg) exceeds the maximum allowed limit!

Correct dose should be: {standard_dose:.0f} mg every {frequency or 12} hours"""
    
    return {
        "status": status,
        "message": message,
        "standard_dose": standard_dose,
        "prescribed_dose": prescribed_dose
    }