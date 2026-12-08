# CodeQuest

A game where you learn programming by doing: lessons, runnable examples, and quests that unlock the next level. The app itself is built with the same tools it teaches, so building it is part of the learning.

## Status

M1 provides a first API with placeholder Python levels.

## Goals

- Learn Python from zero through short lessons and graded quests (3 easy, 2 medium, 1 hard per level)
- Build the backend with FastAPI, Postgres and SQLAlchemy
- Containerise with Docker, test and deploy with GitHub Actions
- Deploy to a Linux cloud server

## Planned stack

- Backend: Python, FastAPI, SQLAlchemy, Alembic, Postgres
- Frontend: React and TypeScript
- Tooling: Docker, GitHub Actions, pytest, Ruff

## Roadmap

- [x] M0: repo, Git workflow
- [ ] M1: first API (FastAPI)
- [ ] M2: database (Postgres, SQLAlchemy)
- [ ] M3: login and progress tracking
- [ ] M4: frontend
- [ ] M5: Docker
- [ ] M6: CI/CD
- [ ] M7: deployment

## Author

Mohammed Aarif, https://www.linkedin.com/in/aarif-m-mohammed

## Run the M1 API

Install Python 3.12, then run these commands from the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend/requirements.txt
Set-Location backend
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to explore the health check and level endpoints. The JSON files in `curriculum/python/` contain placeholder lessons and quests. The API caches them in memory, so restart the server after changing a file. Quest test cases stay on the server and are excluded from responses.

## Test and lint

With the virtual environment activated, run from the repository root:

```powershell
Set-Location backend
python -m pytest
python -m ruff check .
```

`httpx` is included in the requirements because FastAPI's test client uses it.
