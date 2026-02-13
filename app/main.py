from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.db.database import engine, Base
from app.routers import auth, quiz, pages
from app.models import user, question, result

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Quiz Application",
    description="Interactive Quiz System",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(pages.router)
app.include_router(auth.router)
app.include_router(quiz.router)

@app.get("/api/health")
def health_check():
    return {"status": "Ready", "message": "API is running"}