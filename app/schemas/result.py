from pydantic import BaseModel
from datetime import datetime

class QuizResultResponse(BaseModel):
    id: int
    total_questions: int
    correct_answers: int
    percentage: int
    completed_at: datetime
    
    class Config:
        from_attributes = True