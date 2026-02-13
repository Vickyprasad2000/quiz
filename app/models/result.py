from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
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