import uvicorn  # web server
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from forum_app.data.storage import init_database
from forum_app.ui.web import router as ui_router

init_database()

app = FastAPI(title="Forum")

# Postavljanje foldera za static datoteke
app.mount("/static", StaticFiles(directory="forum_app/ui/static"), name="static")

# Uključujemo rute iz UI sloja
app.include_router(ui_router)

if __name__ == "__main__":
    # Aplikacija se pokreće iz ovog file-a
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)