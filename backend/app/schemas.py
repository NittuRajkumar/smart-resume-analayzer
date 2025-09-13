from pydantic import BaseModel
from typing import Optional, List, Any, Dict
from datetime import datetime

class EducationItem(BaseModel):
    institution: Optional[str]
    degree: Optional[str]
    period: Optional[str]
    details: Optional[str]

class ExperienceItem(BaseModel):
    company: Optional[str]
    title: Optional[str]
    start: Optional[str]
    end: Optional[str]
    bullets: Optional[List[str]]

class ExtractedResume(BaseModel):
    id: str
    filename: str
    uploaded_at: datetime
    name: Optional[str]
    title: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    location: Optional[str]
    summary: Optional[str]
    education: Optional[List[EducationItem]]
    experience: Optional[List[ExperienceItem]]
    core_skills: Optional[List[str]]
    soft_skills: Optional[List[str]]
    projects: Optional[List[Dict[str, Any]]]
    certifications: Optional[List[str]]
    languages: Optional[List[str]]
    raw_text: Optional[str]
    resume_rating: Optional[int]
    improvement_areas: Optional[str]
    upskill_suggestions: Optional[str]
