# A2UI Assistant

An intelligent assistant application with a structured UI component system (A2UI - AI to UI).

## Project Structure

```
├── backend/          - FastAPI backend server
├── frontend/         - React/Vite frontend application
└── shared/           - Shared schemas and utilities
```

## Project Overview

A2UI-powered Intelligent Assistant with Invisible Guardrails

One-line description:
A chat-based enterprise assistant that converts plain text into rich, task-specific UIs (A2UI) while enforcing security guardrails completely behind the scenes.

## Run the demo (backend)

Create a virtualenv and install dependencies:

```bash
cd backend
python -m venv venv
venv\\Scripts\\activate   # On Windows
pip install -r requirements.txt
python app/main.py
```

API: `POST /api/chat/message` JSON body `{ "message": "..." }` returns structured A2UI JSON.

## Run the demo (frontend)

```bash
cd frontend
npm install
npm run dev
```

## Notes

- The backend includes a lightweight PII analyzer/anonymizer for demo purposes.
- If you set `OPENAI_API_KEY` in environment, the backend will use OpenAI to generate structured responses.
- No DB required for the demo.
