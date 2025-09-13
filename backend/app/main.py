import json
import uuid

from datetime import datetime
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv
import os

load_dotenv()

from .db import SessionLocal, engine, Base
from .models import Resume
from .schemas import ExtractedResume
from .utils import extract_text_from_pdf_bytes, guess_name_from_text, first_match
from .llm import analyze_resume_with_llm

# create tables if not exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Resume Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten in production
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/upload", response_model=ExtractedResume)
async def upload_resume(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF supported for this demo.")
    content = await file.read()
    text = extract_text_from_pdf_bytes(content)
    if not text:
        text = content.decode("utf-8", errors="ignore")
    # call LLM or fallback parse
    parsed = analyze_resume_with_llm(text)

    # prepare DB entry
    rid = str(uuid.uuid4())
    db = SessionLocal()
    try:
        r = Resume(
            id=rid,
            filename=file.filename,
            uploaded_at=datetime.utcnow(),
            name=parsed.get("name"),
            title=parsed.get("title"),
            email=parsed.get("email"),
            phone=parsed.get("phone"),
            location=parsed.get("location"),
            summary=parsed.get("summary"),
            education=json.dumps(parsed.get("education", [])),
            experience=json.dumps(parsed.get("experience", [])),
            core_skills=json.dumps(parsed.get("core_skills", [])),
            soft_skills=json.dumps(parsed.get("soft_skills", [])),
            projects=json.dumps(parsed.get("projects", [])),
            certifications=json.dumps(parsed.get("certifications", [])),
            languages=json.dumps(parsed.get("languages", [])),
            raw_text=text,
            resume_rating=int(parsed.get("resume_rating") or 0),
            improvement_areas=parsed.get("improvement_areas"),
            upskill_suggestions=parsed.get("upskill_suggestions"),
        )
        db.add(r)
        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()

    response = {
        "id": rid,
        "filename": file.filename,
        "uploaded_at": r.uploaded_at,
        "name": r.name,
        "title": r.title,
        "email": r.email,
        "phone": r.phone,
        "location": r.location,
        "summary": r.summary,
        "education": json.loads(r.education or "[]"),
        "experience": json.loads(r.experience or "[]"),
        "core_skills": json.loads(r.core_skills or "[]"),
        "soft_skills": json.loads(r.soft_skills or "[]"),
        "projects": json.loads(r.projects or "[]"),
        "certifications": json.loads(r.certifications or "[]"),
        "languages": json.loads(r.languages or "[]"),
        "raw_text": r.raw_text,
        "resume_rating": r.resume_rating,
        "improvement_areas": r.improvement_areas,
        "upskill_suggestions": r.upskill_suggestions,
    }
    return response

@app.get("/api/resumes")
def list_resumes():
    db = SessionLocal()
    try:
        rows = db.query(Resume).order_by(Resume.uploaded_at.desc()).all()
        out = []
        for r in rows:
            out.append({
                "id": r.id,
                "filename": r.filename,
                "uploaded_at": r.uploaded_at.isoformat(),
                "name": r.name,
                "email": r.email,
                "phone": r.phone,
            })
        return out
    finally:
        db.close()

@app.get("/api/resumes/{rid}", response_model=ExtractedResume)
def get_resume(rid: str):
    db = SessionLocal()
    try:
        r = db.query(Resume).filter(Resume.id == rid).first()
        if not r:
            raise HTTPException(status_code=404, detail="Resume not found")
        return {
            "id": r.id,
            "filename": r.filename,
            "uploaded_at": r.uploaded_at,
            "name": r.name,
            "title": r.title,
            "email": r.email,
            "phone": r.phone,
            "location": r.location,
            "summary": r.summary,
            "education": json.loads(r.education or "[]"),
            "experience": json.loads(r.experience or "[]"),
            "core_skills": json.loads(r.core_skills or "[]"),
            "soft_skills": json.loads(r.soft_skills or "[]"),
            "projects": json.loads(r.projects or "[]"),
            "certifications": json.loads(r.certifications or "[]"),
            "languages": json.loads(r.languages or "[]"),
            "raw_text": r.raw_text,
            "resume_rating": r.resume_rating,
            "improvement_areas": r.improvement_areas,
            "upskill_suggestions": r.upskill_suggestions,
        }
    finally:
        db.close()
