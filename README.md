# MedSpaCy Clinical Insights (FastAPI + React)

Clinical-text NLP demo using **medSpaCy** to extract entities and assertion context (negation/uncertainty/historical).

## Features
- Rule-based clinical entity extraction (TargetMatcher)
- Assertion context via medSpaCy ConText (negation, uncertainty, historical, experiencer)
- Basic React UI: paste text, see annotated highlights + entity cards
- Docker + docker-compose

## Run (Dev)

### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd ../frontend
npm install
npm run dev
```
Open `http://localhost:5173`

## Docker
```bash
docker-compose up --build
```

## API
`POST /analyze`
```json
{ "text": "There is no evidence of pneumonia. Continue warfarin." }
```

## Customize
- Edit rules in `backend/app/nlp_pipeline.py` to add more `TargetRule`s.
- For production, consider integrating QuickUMLS / clinical ontologies and adding PHI-safe logging.

## Disclaimer
This is a technical demo and does not provide medical advice.
