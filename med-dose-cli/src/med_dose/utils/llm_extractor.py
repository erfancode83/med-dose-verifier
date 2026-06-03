import requests
import json

def extract_dosage_with_llm(text: str, drug_name: str, indication: str) -> dict:
    """Extract medication dosage from FDA text using DeepSeek API"""
    
    prompt = f"""You are a medical information extraction tool. Never generate new information.

The text below is the official FDA label for the drug {drug_name}.
Target indication: {indication}

Extract ONLY the information that exists in the text.
If information is not found in the text, return null.

Text:
{text[:2000]}

Return output ONLY as JSON (no additional text):
{{
    "dose_mg_per_kg": number (if present in text),
    "max_single_dose_mg": number (if present in text),
    "frequency_hours": number (if present in text)
}}"""

    # Using DeepSeek API (free tier available)
    try:
        response = requests.post(
            "https://api.deepseek.com/v1/chat/completions",
            headers={
                "Authorization": "Bearer YOUR_DEEPSEEK_API_KEY",
                "Content-Type": "application/json"
            },
            json={
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.1  # Minimal creativity for maximum accuracy
            },
            timeout=30
        )
        
        if response.status_code == 200:
            result_text = response.json()["choices"][0]["message"]["content"]
            # Extract JSON from response text
            result_text = result_text.replace("```json", "").replace("```", "").strip()
            return json.loads(result_text)
        else:
            return {"dose_mg_per_kg": None, "max_single_dose_mg": None, "frequency_hours": None}
            
    except Exception as e:
        print(f"LLM Error: {e}")
        return {"dose_mg_per_kg": None, "max_single_dose_mg": None, "frequency_hours": None}