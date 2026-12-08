# AGENTS.md

## What this project is
CodeQuest is a game-style web app that teaches programming through short
lessons, runnable examples and graded quests (3 easy, 2 medium, 1 hard per
level; clearing a level unlocks the next). It starts with Python and later
adds Git, Linux, networking, APIs, databases, Docker and more.

## Who I'm working with (important)
The owner is a beginner-level backend developer using this project to learn
backend engineering hands-on and to build a portfolio piece for entry-level
Python backend jobs. The goal is learning, not just working code.
- Explain what you build in plain English, in code comments and in PR descriptions.
- Prefer simple, readable code over clever code.
- Do not add features, libraries or folders that were not asked for.
- If a request is ambiguous, ask before building.

## Tech stack
- Backend: Python 3.12, FastAPI, Uvicorn, pydantic
- Database (from M2): PostgreSQL, SQLAlchemy 2, Alembic
- Auth (from M3): password hashing and JWT
- Tests and quality: pytest, ruff
- Delivery (later): Docker, Docker Compose, GitHub Actions, a Linux server with Nginx
- Frontend (later): React and TypeScript. A working single-file prototype
  of the game already exists and is not part of this repo yet.

## Repository layout
```text
backend/
  app/
    main.py          app creation and routers
    api/             route handlers
    schemas.py       pydantic response/request models
    services/        business logic (curriculum loading, XP, etc.)
  tests/
curriculum/          lessons and quests as JSON/YAML files (data, not code)
docs/                architecture notes and a learning log
```

## Design rules
- Curriculum is data. Lessons and quests live in files and, later, the database.
  Never hardcode lesson content in application code.
- Never send hidden test cases to the client in API responses.
- Version the API under /api/v1. Use proper status codes and JSON error bodies.
- Keep route handlers thin; put logic in services.
- Never commit secrets. Use environment variables and an .env.example file.

## Workflow
- Work on a branch named for the milestone (for example m1-first-api). Never push to main.
- Small commits with clear messages. Open a pull request when done.
- The PR description must explain what each file does in plain English.
- Every feature needs tests. pytest and ruff must pass before you finish.
- Update README.md with how to run and test whatever you added.

## Milestones (do only the current one)
- M0: repo and Git workflow (done)
- M1: first FastAPI app serving levels from files (current)
- M2: PostgreSQL, SQLAlchemy models, Alembic migrations, seed script
- M3: registration, login (JWT), attempts and progress endpoints
- M4: connect a frontend
- M5: Docker and Compose
- M6: GitHub Actions CI/CD
- M7: deploy to a Linux server with HTTPS

## Definition of done
Tests pass, ruff is clean, the README is updated, the PR explains the change,
and the owner can explain the code without looking at it.
