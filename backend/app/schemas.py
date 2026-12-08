from typing import Literal

from pydantic import BaseModel


class Lesson(BaseModel):
    title: str
    content: str


class Quest(BaseModel):
    id: str
    difficulty: Literal["easy", "med", "hard"]
    prompt: str
    starter_code: str
    hints: list[str]


class Level(BaseModel):
    slug: str
    title: str
    lessons: list[Lesson]
    quests: list[Quest]


class LevelSummary(BaseModel):
    slug: str
    title: str
    quest_count: int
