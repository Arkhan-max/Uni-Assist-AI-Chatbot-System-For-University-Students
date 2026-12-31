# UniAssist: AI-Powered University Student Assistant Chatbot
COMP-212L semester project. The knowledge base is demo data, not official university information.

## Features
Streamlit chat, dashboard, TF-IDF and cosine similarity retrieval, typo correction, document passages,
source and score display, configurable threshold, safe fallback, question submission, categories,
suggestions and follow-ups, session history, feedback, analytics, prepared Urdu FAQs, password-protected admin.

## Run (Python 3.10+)
    python -m venv .venv
    .venv\Scripts\activate        (Linux/macOS: source .venv/bin/activate)
    pip install -r requirements.txt
    streamlit run app.py

Admin (PowerShell): `$env:UNIASSIST_ADMIN_PASSWORD="choose-one"` then run the app.
Tests: `python -m pytest -v`

## Structure
`app.py` entry and style; `views/` screens; `src/` OOP classes; `data/` FAQs, notices, logs; `tests/`; `docs/`.
To add FAQs, use Admin or edit `data/university_faqs.csv` (alternate wordings separated by `|`).

## GitHub
Create an empty public repository, then:

    git init
    git add .
    git commit -m "UniAssist"
    git branch -M main
    git remote add origin <your-repository-url>
    git push -u origin main

## ZIP
Delete `.venv` and caches, then right-click the folder and compress it.
