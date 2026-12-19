# 💼 Job Shughal

AI-powered job companion for Pakistan — built for the **Aspire Pakistan Hackathon**.

**Tech:** Python · Streamlit · Groq API (Llama 3.3) · Claude (optional) · GitHub

## Features
| Page | What it does |
|---|---|
| 🔎 Smart Job Search | Search in Roman Urdu/English; AI extracts filters; skill-match % |
| 📄 AI CV Builder | Urdu/Roman Urdu input → professional English CV + cover letter |
| 🎯 ATS Score Checker | CV vs job description score, missing keywords, improvements |
| 🎤 Mock Interview Coach | Interactive interviewer with feedback and scores |
| 🛡️ Fake Job Detector | Rule-based + AI scam detection for Pakistan-specific patterns |
| 📈 Skill Gap Roadmap | 30/60/90 day free learning plan |
| 🏢 Employer Tools | Better job posts, fair CV ranking |

Language switch: Roman Urdu / English / اردو.

## Run locally
```bash
pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml   # add your keys
streamlit run app.py
```

## Deploy
Push to GitHub → share.streamlit.io → select `app.py` → add `GROQ_API_KEY`
(and optionally `ANTHROPIC_API_KEY`) in **Settings → Secrets**.

## Notes
- `data/jobs.csv` is demo data. Replace with real listings or an API.
- AI output is guidance only; employers should make final hiring decisions.
- Never commit API keys.
