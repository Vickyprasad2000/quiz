from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter(tags=["Pages"])
templates = Jinja2Templates(directory="app/templates")

@router.get("/")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.get("/welcome")
def welcome_page(request: Request):
    return templates.TemplateResponse("welcome.html", {"request": request})

@router.get("/quiz")
def quiz_page(request: Request):
    return templates.TemplateResponse("quiz.html", {"request": request})

@router.get("/result")
def result_page(request: Request):
    return templates.TemplateResponse("result.html", {"request": request})