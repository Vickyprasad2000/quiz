from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.models.question import Question
from app.models.result import QuizResult
from app.schemas.question import QuestionResponse, AnswerSubmit
from app.schemas.result import QuizResultResponse

router = APIRouter(prefix="/quiz", tags=["Quiz"])

@router.get("/questions", response_model=List[QuestionResponse])
def get_all_questions(db: Session = Depends(get_db)):

    questions = db.query(Question).all()
    return questions

@router.post("/check-answer")
def check_answer(answer: AnswerSubmit, db: Session = Depends(get_db)):

    question = db.query(Question).filter(Question.id == answer.question_id).first()
    
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    is_correct = question.correct_answer.upper() == answer.selected_answer.upper()
    
    return {
        "is_correct": is_correct,
        "correct_answer": question.correct_answer,
        "message": "Correct!" if is_correct else "Wrong answer"
    }

@router.post("/submit-result")
def submit_result(
    user_id: int,
    correct_answers: int,
    total_questions: int,
    db: Session = Depends(get_db)
):
    
    percentage = int((correct_answers / total_questions) * 100)
    
    result = QuizResult(
        user_id=user_id,
        total_questions=total_questions,
        correct_answers=correct_answers,
        percentage=percentage
    )
    
    db.add(result)
    db.commit()
    db.refresh(result)
    
    return {
        "message": "Result saved",
        "result": {
            "total_questions": total_questions,
            "correct_answers": correct_answers,
            "percentage": percentage
        }
    }

@router.get("/my-results/{user_id}", response_model=List[QuizResultResponse])
def get_user_results(user_id: int, db: Session = Depends(get_db)):
    results = db.query(QuizResult).filter(QuizResult.user_id == user_id).all()
    return results