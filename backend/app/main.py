from fastapi import FastAPI

from app.api.levels import router as levels_router

app = FastAPI(title="CodeQuest API")
app.include_router(levels_router, prefix="/api/v1")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
