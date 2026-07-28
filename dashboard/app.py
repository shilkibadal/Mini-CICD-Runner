from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from pathlib import Path
import json


app = FastAPI()


BASE_DIR = Path(__file__).resolve().parent


templates = Jinja2Templates(
    directory=str(BASE_DIR / "templates")
)


@app.get("/")
def home(request: Request):

    builds = []

    report_file = BASE_DIR.parent / "reports" / "build_history.json"


    if report_file.exists():

        with open(report_file, "r") as file:
            builds = json.load(file)


    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "builds": builds
        }
    )