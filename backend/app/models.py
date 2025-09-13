from sqlalchemy import Column, String, Integer, Text, DateTime
from .db import Base
from datetime import datetime

class Resume(Base):
    __tablename__ = "resumes"
    id = Column(String, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    name = Column(String, nullable=True)
    title = Column(String, nullable=True)
    email = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    location = Column(String, nullable=True)
    summary = Column(Text, nullable=True)
    education = Column(Text, nullable=True)
    experience = Column(Text, nullable=True)
    core_skills = Column(Text, nullable=True)
    soft_skills = Column(Text, nullable=True)
    projects = Column(Text, nullable=True)
    certifications = Column(Text, nullable=True)
    languages = Column(Text, nullable=True)
    raw_text = Column(Text, nullable=True)
    resume_rating = Column(Integer, nullable=True)
    improvement_areas = Column(Text, nullable=True)
    upskill_suggestions = Column(Text, nullable=True)
