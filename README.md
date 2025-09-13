 # Smart Resume Analyzer

Local dev:
- Backend (FastAPI) runs on port 8000
- Frontend (Vite) runs on 5173

1. Copy `.env.example` -> `.env` and set GEMINI_API_KEY if you will call Gemini.
2. Backend:
   - `cd backend`
   - `python -m venv .venv && source .venv/bin/activate`
   - `pip install -r requirements.txt`
   - `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
3. Frontend:
   - `cd frontend`
   - `npm install`
   - `npm run dev`

The frontend proxies to `/api` endpoints; CORS is enabled in backend for development.
