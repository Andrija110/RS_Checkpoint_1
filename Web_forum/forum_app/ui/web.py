from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from forum_app.data.storage import get_database
from forum_app.core import services

# Kreiramo router (grupu ruta)
router = APIRouter()

# Postavljanje foldera za HTML predloške
templates = Jinja2Templates(directory="forum_app/ui/templates")

@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    db = get_database()
    # Zovemo core servis za podatke
    posts = services.get_all_posts(db)
    return templates.TemplateResponse("index.html", {"request": request, "posts": posts})

@router.post("/objavi")
async def create_post(
    title: str = Form(...), 
    content: str = Form(...),     
):
    db = get_database()
    # Zovemo core servis za spremanje
    services.create_new_post(db, title, content)

    # Preusmjeravamo natrag na naslovnicu
    return RedirectResponse(url="/", status_code=303)