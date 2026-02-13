#!/usr/bin/env python3
"""
Complete Quiz Application File Creator
Creates all necessary Python files for the quiz application
"""

import os

def create_file(path, content):
    """Create a file with given content"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ Created: {path}")

# ============ FILE CONTENTS ============

# app/core/config.py
config_content = '''from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Quiz Application"
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    DATABASE_URL: str = "sqlite:///./quiz.db"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    
    class Config:
        env_file = ".env"

settings = Settings()
'''

# app/core/security.py
security_content = '''from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
'''

# app/db/database.py
database_content = '''from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
'''

# app/models/user.py
user_model_content = '''from sqlalchemy import Column, Integer, String, Boolean
from app.db.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
'''

# app/models/question.py
question_model_content = '''from sqlalchemy import Column, Integer, String, Text
from app.db.database import Base

class Question(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True, index=True)
    question_text = Column(Text)
    option_a = Column(String)
    option_b = Column(String)
    option_c = Column(String)
    option_d = Column(String)
    correct_answer = Column(String)
    category = Column(String, default="General")
'''

# app/models/result.py
result_model_content = '''from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.db.database import Base

class QuizResult(Base):
    __tablename__ = "quiz_results"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    total_questions = Column(Integer)
    correct_answers = Column(Integer)
    percentage = Column(Integer)
    completed_at = Column(DateTime, server_default=func.now())
'''

# app/schemas/user.py
user_schema_content = '''from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    full_name: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    class Config:
        from_attributes = True
'''

# app/schemas/question.py
question_schema_content = '''from pydantic import BaseModel

class QuestionResponse(BaseModel):
    id: int
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    class Config:
        from_attributes = True

class AnswerSubmit(BaseModel):
    question_id: int
    selected_answer: str
'''

# app/schemas/result.py
result_schema_content = '''from pydantic import BaseModel
from datetime import datetime

class QuizResultResponse(BaseModel):
    id: int
    total_questions: int
    correct_answers: int
    percentage: int
    completed_at: datetime
    class Config:
        from_attributes = True
'''

# app/routers/auth.py
auth_router_content = '''from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.username == user.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username exists")
    db_user = User(username=user.username, email=user.email, 
                   hashed_password=hash_password(user.password), full_name=user.full_name)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return {"message": "Registration successful", "username": db_user.username}

@router.post("/login")
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == credentials.username).first()
    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.username, "user_id": user.id})
    return {"access_token": token, "token_type": "bearer", "username": user.username, "full_name": user.full_name}
'''

# app/routers/quiz.py
quiz_router_content = '''from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.models.question import Question
from app.models.result import QuizResult
from app.schemas.question import QuestionResponse, AnswerSubmit

router = APIRouter(prefix="/quiz", tags=["Quiz"])

@router.get("/questions", response_model=List[QuestionResponse])
def get_questions(db: Session = Depends(get_db)):
    return db.query(Question).all()

@router.post("/check-answer")
def check_answer(answer: AnswerSubmit, db: Session = Depends(get_db)):
    q = db.query(Question).filter(Question.id == answer.question_id).first()
    if not q:
        raise HTTPException(404, "Not found")
    correct = q.correct_answer.upper() == answer.selected_answer.upper()
    return {"is_correct": correct, "correct_answer": q.correct_answer, 
            "message": "Correct!" if correct else "Wrong"}

@router.post("/submit-result")
def submit_result(user_id: int, correct_answers: int, total_questions: int, db: Session = Depends(get_db)):
    pct = int((correct_answers / total_questions) * 100)
    r = QuizResult(user_id=user_id, total_questions=total_questions, correct_answers=correct_answers, percentage=pct)
    db.add(r)
    db.commit()
    return {"message": "Saved", "result": {"total": total_questions, "correct": correct_answers, "percentage": pct}}
'''

# app/routers/pages.py
pages_router_content = '''from fastapi import APIRouter, Request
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
'''

# app/main.py
main_content = '''from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import engine, Base
from app.routers import auth, quiz, pages
from app.models import user, question, result

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Quiz Application", version="1.0.0")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, 
                   allow_methods=["*"], allow_headers=["*"])

try:
    app.mount("/static", StaticFiles(directory="app/static"), name="static")
except:
    pass

app.include_router(pages.router)
app.include_router(auth.router)
app.include_router(quiz.router)

@app.get("/api/health")
def health():
    return {"status": "OK"}
'''

# ============ CREATE ALL FILES ============

print("\n🎨 Creating all Python files...")
print("=" * 50)

create_file("app/core/config.py", config_content)
create_file("app/core/security.py", security_content)
create_file("app/db/database.py", database_content)
create_file("app/models/user.py", user_model_content)
create_file("app/models/question.py", question_model_content)
create_file("app/models/result.py", result_model_content)
create_file("app/schemas/user.py", user_schema_content)
create_file("app/schemas/question.py", question_schema_content)
create_file("app/schemas/result.py", result_schema_content)
create_file("app/routers/auth.py", auth_router_content)
create_file("app/routers/quiz.py", quiz_router_content)
create_file("app/routers/pages.py", pages_router_content)
create_file("app/main.py", main_content)

print("\n" + "=" * 50)
print("✅ ALL FILES CREATED SUCCESSFULLY!")
print("\n📋 Next steps:")
print("1. pip install pydantic-settings")
print("2. python add_questions.py")
print("3. uvicorn app.main:app --reload")
print("\n🎉 Setup complete!")
