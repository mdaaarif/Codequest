import json
from functools import lru_cache
from pathlib import Path

from app.schemas import Level, LevelSummary

# Resolve from this file so the API works regardless of the working directory.
CURRICULUM_DIR = Path(__file__).resolve().parents[3] / "curriculum" / "python"


@lru_cache(maxsize=1)
def load_levels() -> tuple[Level, ...]:
    """Read the level files once per process; restart after editing them."""
    levels = []
    for path in sorted(CURRICULUM_DIR.glob("*.json")):
        with path.open(encoding="utf-8") as file:
            # The public model excludes quest tests, so they cannot reach clients.
            levels.append(Level.model_validate(json.load(file)))
    return tuple(levels)


def list_levels() -> list[LevelSummary]:
    return [
        LevelSummary(slug=level.slug, title=level.title, quest_count=len(level.quests))
        for level in load_levels()
    ]


def get_level(slug: str) -> Level | None:
    return next((level for level in load_levels() if level.slug == slug), None)
