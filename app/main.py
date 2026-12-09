from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from datetime import datetime

from app.content import get_project, load_projects

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Portfolio")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")
templates.env.globals["current_year"] = datetime.now().year


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"title": "Home", "projects": load_projects()},
    )

@app.get("/about", response_class=HTMLResponse)
def about(request: Request):
    return templates.TemplateResponse(request, "about.html", {"title": "About"})

@app.get("/work", response_class=HTMLResponse)
def work(request: Request):
    return templates.TemplateResponse(
        request,
        "work.html",
        {"title": "Work", "projects": load_projects()},
    )

@app.get("/work/{slug}", response_class=HTMLResponse)
def case_study(request: Request, slug: str):
    project = get_project(slug)
    if project is None:
        raise HTTPException(status_code=404, detail="Case study not found")
    return templates.TemplateResponse(
        request,
        "case_study.html",
        {"title": project.title, "project": project},
    )

@app.get("/health")
def health():
    return {"status": "ok"}