from functools import lru_cache
from pathlib import Path

import yaml
from pydantic import BaseModel

CONTENT_DIR = Path(__file__).resolve().parent.parent / "content"


class Project(BaseModel):
    slug: str
    order: int = 0
    title: str
    summary: str
    org: str
    role: str
    problem: str
    actions: list[str]
    outcome: str
    tags: list[str] = []


class Article(BaseModel):
    title: str
    url: str
    topic: str


class Talk(BaseModel):
    title: str
    url: str
    description: str


def _read_yaml(path: Path):
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


@lru_cache
def load_projects() -> list[Project]:
    files = sorted((CONTENT_DIR / "projects").glob("*.yaml"))
    projects = [Project(**_read_yaml(path)) for path in files]
    return sorted(projects, key=lambda p: p.order)


def get_project(slug: str) -> Project | None:
    return next((p for p in load_projects() if p.slug == slug), None)


@lru_cache
def load_articles() -> list[Article]:
    return [Article(**item) for item in _read_yaml(CONTENT_DIR / "writing.yaml")]


@lru_cache
def load_talks() -> list[Talk]:
    return [Talk(**item) for item in _read_yaml(CONTENT_DIR / "talks.yaml")]