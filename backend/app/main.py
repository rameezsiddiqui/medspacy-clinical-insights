import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from .schemas import AnalyzeRequest, AnalyzeResponse, EntityOut
from .nlp_pipeline import build_nlp

load_dotenv()
app = FastAPI(title="MedSpaCy Clinical Insights", version="1.0.0")

cors = os.getenv("CORS_ORIGINS", "*")
allow = cors.split(",") if cors != "*" else ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

nlp = build_nlp()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(req: AnalyzeRequest):
    doc = nlp(req.text)
    entities = []

    # Map entities to sections if sectionizer is present
    sectionizer = nlp.get_pipe("medspacy_sectionizer") if "medspacy_sectionizer" in nlp.pipe_names else None
    span_to_section = {}
    if sectionizer:
        for section in doc._.sections:
            for ent in section.ents:
                span_to_section[(ent.start_char, ent.end_char)] = section.title

    for ent in doc.ents:
        key = (ent.start_char, ent.end_char)
        entities.append(EntityOut(
            text=ent.text,
            label=ent.label_,
            start=ent.start_char,
            end=ent.end_char,
            negated=bool(getattr(ent._, "is_negated", False)),
            uncertain=bool(getattr(ent._, "is_uncertain", False)),
            historical=bool(getattr(ent._, "is_historical", False)),
            experiencer=str(getattr(ent._, "experiencer", "patient")),
            section=span_to_section.get(key)
        ))
    return AnalyzeResponse(entities=entities)
