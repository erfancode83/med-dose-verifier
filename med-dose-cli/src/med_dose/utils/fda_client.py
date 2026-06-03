import requests
import os
from dotenv import load_dotenv

load_dotenv()

FDA_API_KEY = os.getenv("FDA_API_KEY", "")

def fetch_drug_label(drug_name: str) -> str:
    """Get drug label text from OpenFDA"""
    url = f"https://api.fda.gov/drug/label.json?search=openfda.brand_name:{drug_name}&limit=1"
    
    if FDA_API_KEY:
        url += f"&api_key={FDA_API_KEY}"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("results"):
                result = data["results"][0]
                dosage = result.get("dosage_and_administration", [""])[0]
                indications = result.get("indications_and_usage", [""])[0]
                return f"{dosage}\n\n{indications}"
        return None
    except Exception as e:
        print(f"خطا در اتصال به FDA: {e}")
        return None