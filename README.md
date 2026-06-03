markdown

# 💊 Med Dose Validator

<div align="center">

**AI-powered clinical dosage verification tool for nursing and medical education**

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status](https://img.shields.io/badge/status-educational%20only-red.svg)]()
[![FDA API](https://img.shields.io/badge/Data-FDA%20OpenAPI-green)](https://open.fda.gov/)

</div>

---



<div align="center">



**This software is for EDUCATIONAL PURPOSES ONLY**

</div>

 / NO WARRANTY
> **The system may calculate incorrect doses.**
> **Always consult a licensed physician or pharmacist.**

---

## 📋 What is this?

Med Dose Validator is a command-line tool that helps **nursing and medical students** practice medication dose verification against FDA guidelines.

### How it works:

Doctor prescribes: Vancomycin 2000mg
↓
You enter: drug, dose, weight, age, gender, indication
↓
Tool checks FDA database + AI extracts standard dosage
↓
Output: "✅ Correct" or "⚠️ Too low" or "🚨 Too high"
text


### Features

| Feature | Description |
|---------|-------------|
| 🔍 **FDA Data** | Fetches official drug labels from FDA OpenFDA API |
| 🤖 **AI Extraction** | Uses LLM to extract dosage from medical text |
| ⚖️ **Weight-Based** | Calculates dose per kg of patient weight |
| 👤 **Patient Context** | Considers age, weight, gender, and medical condition |
| 🔌 **n8n Integration** | Can be used as webhook for automation |
| 📱 **Telegram Ready** | Can be connected to Telegram bot |

---

## ⚙️ Installation

### Prerequisites

- Python 3.11 or higher
- pip

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/med-dose-validator.git
cd med-dose-validator

Step 2: Create virtual environment

Windows:
bash

python -m venv venv
venv\Scripts\activate

Linux/macOS:
bash

python3 -m venv venv
source venv/bin/activate

Step 3: Install dependencies
bash

pip install -r requirements.txt

Step 4: Install the package
bash

pip install -e .

🔑 Configuration (REQUIRED)

You must set up your own API keys. No keys are included in this repository.
Step 1: Get your API Keys
📌 FDA API Key (Free)

    Go to https://open.fda.gov/api/register/

    Enter your email address

    Copy the API key you receive

📌 LLM API Key (Choose one - Free options available)

Option A: OpenRouter (Recommended)

    Go to https://openrouter.ai/

    Sign up for a free account

    Go to Keys section and create a new key

Option B: DeepSeek Direct

    Go to https://platform.deepseek.com/

    Sign up for a free account

    Copy your API key

Step 2: Create .env file

Copy the example file and edit it:
bash

cp .env.example .env

Then open .env and add your keys:
env

# REQUIRED - FDA API Key
FDA_API_KEY=your_fda_api_key_here

# REQUIRED - LLM API Key (choose one)
OPENROUTER_API_KEY=your_openrouter_api_key_here

# OR for DeepSeek:
# DEEPSEEK_API_KEY=your_deepseek_key_here

# REQUIRED - Change this to your project path
PROJECT_PATH=C:\Users\YourName\med-dose-validator

Step 3: Set your project path

Change PROJECT_PATH in .env to where you installed this tool.
🚀 Usage
Basic Command
bash

med-dose verify \
  --drug vancomycin \
  --prescribed-dose 1000 \
  --weight-kg 75 \
  --age 45 \
  --gender male \
  --indication meningitis

Command Options
Option	Required	Description	Example
--drug	✅ Yes	Drug name	vancomycin
--prescribed-dose	✅ Yes	Doctor's prescribed dose (mg)	1000
--weight-kg	✅ Yes	Patient weight in kg	75
--age	✅ Yes	Patient age in years	45
--gender	❌ No	Patient gender (default: male)	male or female
--indication	✅ Yes	Medical condition	meningitis, sepsis
JSON Output (for automation)
bash

med-dose verify --drug vancomycin --prescribed-dose 1000 --weight-kg 75 --age 45 --gender male --indication meningitis --output json

📤 Example Outputs
✅ Correct Dose
text

==================================================
💊 Drug: VANCOMYCIN
📋 Indication: meningitis
👤 Patient: 45y, 75kg, male
--------------------------------------------------
✅ Prescribed dose (1000 mg) is correct for meningitis.
==================================================

⚠️ Dose Too Low
text

==================================================
💊 Drug: VANCOMYCIN
📋 Indication: meningitis
👤 Patient: 45y, 75kg, male
--------------------------------------------------
⚠️ Prescribed dose (500 mg) is LOWER than standard (1125 mg)

Correct dose should be: 1125 mg every 12 hours
==================================================

🚨 Dose Too High
text

==================================================
💊 Drug: VANCOMYCIN
📋 Indication: meningitis
👤 Patient: 45y, 75kg, male
--------------------------------------------------
🚨 Prescribed dose (2500 mg) is HIGHER than standard (1125 mg)

Correct dose should be: 1125 mg every 12 hours
==================================================

🔌 n8n Integration (Optional)

    Install Docker and run n8n:

bash

docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n

    Open n8n at http://localhost:5678

    Create a workflow with Webhook → Execute Command → Respond to Webhook

    Use this command in Execute Command node:

bash

cd YOUR_PROJECT_PATH && venv\Scripts\activate && med-dose verify --drug "{{$json.drug}}" --prescribed-dose {{$json.prescribed_dose}} --weight-kg {{$json.weight_kg}} --age {{$json.age}} --gender {{$json.gender}} --indication {{$json.indication}}

🗂️ Project Structure
text

med-dose-validator/
├── src/med_dose/
│   ├── models/
│   │   ├── patient.py
│   │   └── dosage_extract.py
│   ├── utils/
│   │   ├── fda_client.py
│   │   ├── llm_extractor.py
│   │   └── regex_validator.py
│   ├── verify.py
│   └── cli.py
├── requirements.txt
├
├── setup.py
├── LICENSE
├── DISCLAIMER.md
└── README.md

⚠️ Limitations
Limitation	Description
Accuracy	The system MAY calculate incorrect doses
Drug Coverage	Only drugs in FDA OpenFDA database
Pediatric	Limited validation for patients under 2 years
Interactions	Does NOT check drug-drug interactions
Allergies	Does NOT check for drug allergies
🔧 Troubleshooting
Problem	Solution
ModuleNotFoundError	Run pip install -e .
FDA API key not found	Check .env file has FDA_API_KEY=
LLM extraction failed	Check your OpenRouter/DeepSeek API key
Drug not found	Verify drug name spelling
📚 Sources

    FDA Data: OpenFDA API

    Dosing Guidelines: Extracted from official FDA drug labels

    LLM Provider: OpenRouter / DeepSeek

📄 License

MIT License - See LICENSE file.
⚠️ FINAL WARNING

    THIS SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

    The authors assume NO LIABILITY for any medication errors, patient harm, or other damages.

    You are responsible for verifying all calculations with a licensed healthcare professional.

<div align="center">

Made for nursing and medical education

⬆ Back to top
</div> ```
