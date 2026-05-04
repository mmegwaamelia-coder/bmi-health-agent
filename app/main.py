from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import engine, Base
from app.routers import health

Base.metadata.create_all(bind=engine)

app = FastAPI(title="BMI Health Agent", version="1.0.0")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

app.include_router(health.router)


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
