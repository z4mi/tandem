# Tandem Engineering Project

This repository contains the backend and frontend for our SaaS product.

## Project Structure

- `/backend`: Python project with FastAPI
- `/frontend`: React + TypeScript project with Vite

## Getting Started

### Backend

1. Navigate to `/backend`
2. Create a virtual environment: `python3 -m venv venv`
3. Activate the virtual environment: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Seed the database (optional): `PYTHONPATH=. python seed.py`
6. Run the server: `uvicorn app.main:app --reload`

### Services

- **REST API**: FastAPI application in `/backend/app/main.py`.
- **Email Ingestion**: Logic in `/backend/app/ingestion.py`. Polls and processes incoming compliance emails.
- **AI Analysis**: Logic in `/backend/app/analysis.py`. Extracts structured metadata from cases and attachments (PDFs).

### Frontend

1. Navigate to `/frontend`
2. Install dependencies: `npm install`
3. Run the dev server: `npm run dev`
