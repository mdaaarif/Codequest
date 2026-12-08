# CodeQuest: Architecture
 
CodeQuest is a game-style web app that teaches programming through short lessons, runnable examples and graded quests. This document describes how the system is designed. Sections marked **Planned** are not built yet.
 
## Status
 
| Part | State |
|---|---|
| Single-file prototype (7 levels, 42 quests, in-browser Python, hints, XP) | Built, see `prototype/` |
| FastAPI backend | Planned (M1 to M3) |
| PostgreSQL database | Planned (M2) |
| Docker, CI/CD, deployment | Planned (M5 to M7) |
 
## Goals
 
- Teach programming from zero by doing, not by watching videos.
- Build the app with the same tools it teaches (FastAPI, PostgreSQL, SQLAlchemy, Docker, CI/CD, Linux), so building it is part of the learning.
- Keep the curriculum as data, so new lessons never need application code changes.
 
## System overview (Planned)
 
```text
Browser (React app + Python runner in a Web Worker)
        |  HTTPS
     Nginx (reverse proxy, TLS)
        |
   FastAPI (REST API, auth, game logic)
        |
   SQLAlchemy
        |
   PostgreSQL
 
GitHub -> GitHub Actions (lint, test, build image, deploy)
```
 
The whole stack runs locally with Docker Compose and in production on a Linux cloud server.
 
| Component | Responsibility |
|---|---|
| Frontend | Screens, lesson flow, code editor, game UI |
| Python runner | Runs learner code in the browser, with a timeout so infinite loops can be stopped |
| API (FastAPI) | Serves the curriculum, records attempts and progress, calculates XP and mastery, authenticates users |
| Database (PostgreSQL) | Users, curriculum, attempts, progress, mastery |
| Nginx | HTTPS and routing |
| CI/CD | Automated checks and deployment |
 
## Technology choices
 
| Layer | Choice | Reason |
|---|---|---|
| Backend | Python 3.12, FastAPI | Typed, fast to build, automatic API docs |
| ORM and migrations | SQLAlchemy 2, Alembic | Standard Python database tooling |
| Database | PostgreSQL | Relational data with clear relationships |
| Auth | Password hashing and JWT | Core web security practice |
| Tests and quality | pytest, ruff | Automated checks |
| Containers | Docker, Docker Compose | Reproducible environments |
| CI/CD | GitHub Actions | Runs on every push |
| Frontend | React and TypeScript | Planned after the API works |
 
## Data model (Planned)
 
```text
users --< attempts >-- quests >-- levels >-- worlds
  |                      |          |
  +--< progress          +--< test_cases
  +--< mastery >-- concepts --< lessons
```
 
| Table | Key columns |
|---|---|
| users | id, email, password_hash, display_name, created_at |
| worlds | id, slug, title, story_intro, order |
| levels | id, world_id, slug, title, order |
| concepts | id, level_id, name |
| lessons | id, level_id, order, title, body_md, example_code, challenge_text |
| quests | id, level_id, order, difficulty, prompt, starter_code, hint_1, hint_2, xp |
| test_cases | id, quest_id, expression, expected, hidden |
| attempts | id, user_id, quest_id, code, passed, hints_used, runtime_ms, created_at |
| progress | user_id, level_id, lessons_done, quests_done, completed_at |
| mastery | user_id, concept_id, score, next_review_at |
| achievements | id, slug, title, description |
| user_achievements | user_id, achievement_id, earned_at |
 
Mastery is separate from XP. It rises when a learner solves without hints and passes revision challenges, and it decays over time, which schedules revisions.
 
## API design (Planned)
 
All routes are versioned under `/api/v1` and return JSON with proper status codes.
 
| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Liveness check |
| POST | /auth/register, /auth/login | Create an account, get a token |
| GET | /worlds | World map with completion percentage |
| GET | /levels/{slug} | A level with lessons and quests |
| GET | /quests/{id} | Quest details (hidden tests are never sent) |
| POST | /quests/{id}/attempts | Record an attempt and return the XP awarded |
| GET | /progress | Overall progress, XP and rank |
| GET | /revisions/due | Concepts due for spaced repetition |
| GET | /library | Everything the learner has covered |
 
## Lesson flow
 
1. **Discover:** a short story hook.
2. **Understand:** a small lesson on one idea.
3. **Observe:** a solved example.
4. **Experiment:** editable code the learner can run and change.
5. **Practice:** six quests (3 easy, 2 medium, 1 hard).
6. **Master:** a final check. Clearing it unlocks the next level.
 
## Evaluation engine
 
- Each quest is a function with visible and hidden test cases.
- Learner code runs in the browser. A timeout stops infinite loops and shows a clear message.
- Errors are translated into plain language, and each quest has two levels of hints (a nudge, then the approach).
- Tests run client side in the first version, which is acceptable for a personal learning app. The API still records attempts and recomputes XP on the server, so server-side sandboxed execution can be added later.
 
## Curriculum as data
 
Lessons and quests live in files and are loaded into the database by a seed script. Application code never contains lesson content.
 
```yaml
id: e1-chai-total
difficulty: easy
prompt: Return the bill for cups cups at price each.
starter_code: |
  def chai_total(cups, price):
      pass
tests:
  - {call: "chai_total(3, 10)", expect: "30"}
hints:
  - Multiply the two inputs.
  - return cups * price
```
 
## Repository layout (Planned)
 
```text
codequest/
  prototype/           working single-file prototype
  backend/
    app/
      api/             route handlers
      models/          SQLAlchemy models
      schemas/         pydantic models
      services/        XP, mastery, curriculum logic
      core/            config, security
    alembic/           migrations
    tests/
  curriculum/          lessons and quests as files
  deploy/              nginx and compose configuration
  docs/                architecture notes and learning log
  .github/workflows/   CI/CD
```
 
## Roadmap
 
| Milestone | Deliverable |
|---|---|
| M0 | Repository and Git workflow (done) |
| M1 | First FastAPI app serving levels from files, with tests |
| M2 | PostgreSQL, SQLAlchemy models, Alembic migrations, seed script |
| M3 | Registration, login (JWT), attempts and progress endpoints |
| M4 | Frontend connected to the API |
| M5 | Docker and Docker Compose |
| M6 | GitHub Actions pipeline |
| M7 | Deployment to a Linux server with HTTPS |
| M8 | XP, ranks, mastery and spaced repetition |
| M9 | Flask and Django practice apps and framework comparison lessons |
 
## Design principles
 
- Learning comes first. If a lesson is confusing or boring, fix it before adding a feature.
- Curriculum is data, not code.
- Hidden test cases are never sent to the client.
- Every change goes through a branch and a pull request, with tests.
- Keep route handlers thin and put logic in services.
 
