from sqlalchemy import Column, Integer, String, Text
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