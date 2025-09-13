"""
llm.py
---------
Contains an adapter function `analyze_resume_with_llm(text)` which calls your LLM
(e.g., Gemini via LangChain or google-generativeai SDK), and returns a dict
matching the ExtractedResume schema items (or at least those fields the frontend uses).

This file intentionally includes:
 - a simple fallback heuristic implementation (no network calls)
 - commented examples showing how to integrate via LangChain or google-generativeai

IMPORTANT:
 - Replace placeholders with your real API key and SDK calls.
 - Use temperature=0 and instruct the model to output strict JSON.
"""

import os
import json
from dotenv import load_dotenv
from typing import Dict, Any

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-mini")

def analyze_resume_with_llm(text: str) -> Dict[str, Any]:
    """
    Main function: call your LLM here and return structured JSON/dict.

    For now this returns a best-effort local parse + placeholders; replace
    the body with a genuine LLM call.
    """
    # --- simple heuristic / placeholder ---
    from .utils import first_match, EMAIL_RE, PHONE_RE, guess_name_from_text
    name = guess_name_from_text(text)
    email = first_match(EMAIL_RE, text)
    phone = first_match(PHONE_RE, text)
    core_skills = []
    # simple skills heuristic: find 'skills' line
    for line in (text or "").splitlines():
        if 'skill' in line.lower():
            # take subsequent tokens separated by commas
            parts = line.split(':')[-1]
            core_skills = [p.strip() for p in parts.replace('|', ',').split(',') if p.strip()]
            break

    # placeholder recommendations
    resume_rating = 6
    improvement_areas = "Quantify achievements, use action verbs, list key technologies per project, and keep it to 1-2 pages when possible."
    upskill_suggestions = "Consider cloud (AWS/GCP), system design, automated testing, and deepening expertise in relevant frameworks."

    return {
        "name": name,
        "title": None,
        "email": email,
        "phone": phone,
        "location": None,
        "summary": None,
        "education": [],
        "experience": [],
        "core_skills": core_skills,
        "soft_skills": [],
        "projects": [],
        "certifications": [],
        "languages": [],
        "resume_rating": resume_rating,
        "improvement_areas": improvement_areas,
        "upskill_suggestions": upskill_suggestions,
    }

# --------------------- Example: LangChain (conceptual) ---------------------
# The code below is intentionally commented and illustrative. Uncomment and adapt
# to your installed langchain & google SDK versions if you want to use a chain.
#
# from langchain import PromptTemplate, LLMChain
# from langchain.chat_models import ChatGoogleGemini
#
# def analyze_resume_with_llm(text: str) -> Dict[str, Any]:
#     prompt = PromptTemplate(
#         input_variables=["text"],
#         template="""
# You are a resume extraction assistant. Given the resume text, output a strict JSON object with keys:
# name, title, email, phone, location, summary, education (list of {institution, degree, period}),
# experience (list of {company, title, start, end, bullets}), core_skills, soft_skills, projects,
# certifications, languages, resume_rating (1-10), improvement_areas, upskill_suggestions.
#
# Output only valid JSON.
#
# Resume text:
# {text}
# """
#     )
#     llm = ChatGoogleGemini(model="gemini-mini", temperature=0)
#     chain = LLMChain(llm=llm, prompt=prompt)
#     resp = chain.run({"text": text})
#     return json.loads(resp)
#
# ----------------- Example: google-generativeai direct (conceptual) ----------------
# import google.generativeai as genai
# genai.configure(api_key=GEMINI_API_KEY)
# def analyze_resume_with_llm(text):
#     system = "You are a JSON-output resume parser..."
#     prompt = f"{system}\n\nResume:\n{text}\n\nRespond with JSON..."
#     response = genai.chat.create(
#         model=GEMINI_MODEL,
#         messages=[{"role": "system", "content": system}, {"role": "user", "content": text}],
#         temperature=0,
#     )
#     # response.content may contain text; parse to JSON
#     raw = response.last or response.candidates[0].content
#     return json.loads(raw)
#
# -------------------------------------------------------------------------------
