from fastapi import APIRouter, HTTPException

from app.schemas import Level, LevelSummary
from app.services.curriculum import get_level, list_levels

router = APIRouter(prefix="/levels", tags=["levels"])


@router.get("", response_model=list[LevelSummary])
def levels() -> list[LevelSummary]:
    return list_levels()


@router.get("/{slug}", response_model=Level)
def level_detail(slug: str) -> Level:
    level = get_level(slug)
    if level is None:
        raise HTTPException(status_code=404, detail="Level not found")
    return level
