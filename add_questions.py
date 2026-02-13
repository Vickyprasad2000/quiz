from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine
from app.models.question import Question
from app.db.database import Base

Base.metadata.create_all(bind=engine)

def add_sample_questions():

    db = SessionLocal()
    
    questions = [
        {
            "question_text": "What is the capital of India?",
            "option_a": "Mumbai",
            "option_b": "New Delhi",
            "option_c": "Kolkata",
            "option_d": "Chennai",
            "correct_answer": "B"
        },
        {
            "question_text": "Which planet is known as the Red Planet?",
            "option_a": "Venus",
            "option_b": "Mars",
            "option_c": "Jupiter",
            "option_d": "Saturn",
            "correct_answer": "B"
        },
        {
            "question_text": "Who wrote the Indian National Anthem?",
            "option_a": "Bankim Chandra Chatterjee",
            "option_b": "Rabindranath Tagore",
            "option_c": "Sarojini Naidu",
            "option_d": "Subhash Chandra Bose",
            "correct_answer": "B"
        },
        {
            "question_text": "What is 15 + 25?",
            "option_a": "35",
            "option_b": "40",
            "option_c": "45",
            "option_d": "50",
            "correct_answer": "B"
        },
        {
            "question_text": "Which is the largest ocean?",
            "option_a": "Atlantic",
            "option_b": "Indian",
            "option_c": "Pacific",
            "option_d": "Arctic",
            "correct_answer": "C"
        },
        {
            "question_text": "How many days are there in a leap year?",
            "option_a": "365",
            "option_b": "366",
            "option_c": "364",
            "option_d": "367",
            "correct_answer": "B"
        },
        {
            "question_text": "What is the boiling point of water?",
            "option_a": "90°C",
            "option_b": "100°C",
            "option_c": "110°C",
            "option_d": "120°C",
            "correct_answer": "B"
        },
        {
            "question_text": "Who is known as the Father of Computer?",
            "option_a": "Bill Gates",
            "option_b": "Steve Jobs",
            "option_c": "Charles Babbage",
            "option_d": "Alan Turing",
            "correct_answer": "C"
        },
        {
            "question_text": "How many continents are there?",
            "option_a": "5",
            "option_b": "6",
            "option_c": "7",
            "option_d": "8",
            "correct_answer": "C"
        },
        {
            "question_text": "What is the square root of 64?",
            "option_a": "6",
            "option_b": "7",
            "option_c": "8",
            "option_d": "9",
            "correct_answer": "C"
        },
        {
            "question_text": "Which gas do plants absorb?",
            "option_a": "Oxygen",
            "option_b": "Nitrogen",
            "option_c": "Carbon Dioxide",
            "option_d": "Hydrogen",
            "correct_answer": "C"
        },
        {
            "question_text": "Who painted the Mona Lisa?",
            "option_a": "Michelangelo",
            "option_b": "Leonardo da Vinci",
            "option_c": "Pablo Picasso",
            "option_d": "Vincent van Gogh",
            "correct_answer": "B"
        },
        {
            "question_text": "What is the largest mammal?",
            "option_a": "Elephant",
            "option_b": "Blue Whale",
            "option_c": "Giraffe",
            "option_d": "Hippopotamus",
            "correct_answer": "B"
        },
        {
            "question_text": "How many states are in India?",
            "option_a": "27",
            "option_b": "28",
            "option_c": "29",
            "option_d": "30",
            "correct_answer": "B"
        },
        {
            "question_text": "What is the speed of light?",
            "option_a": "3 × 10⁸ m/s",
            "option_b": "2 × 10⁸ m/s",
            "option_c": "4 × 10⁸ m/s",
            "option_d": "5 × 10⁸ m/s",
            "correct_answer": "A"
        },
        {
            "question_text": "Which vitamin is produced by sunlight?",
            "option_a": "Vitamin A",
            "option_b": "Vitamin B",
            "option_c": "Vitamin C",
            "option_d": "Vitamin D",
            "correct_answer": "D"
        },
        {
            "question_text": "What is the currency of Japan?",
            "option_a": "Yuan",
            "option_b": "Won",
            "option_c": "Yen",
            "option_d": "Rupee",
            "correct_answer": "C"
        },
        {
            "question_text": "How many bones are in the human body?",
            "option_a": "196",
            "option_b": "206",
            "option_c": "216",
            "option_d": "226",
            "correct_answer": "B"
        },
        {
            "question_text": "Which is the smallest country?",
            "option_a": "Monaco",
            "option_b": "Vatican City",
            "option_c": "San Marino",
            "option_d": "Liechtenstein",
            "correct_answer": "B"
        },
        {
            "question_text": "What is H2O?",
            "option_a": "Oxygen",
            "option_b": "Hydrogen",
            "option_c": "Water",
            "option_d": "Carbon",
            "correct_answer": "C"
        },
        {
            "question_text": "Who discovered gravity?",
            "option_a": "Albert Einstein",
            "option_b": "Isaac Newton",
            "option_c": "Galileo Galilei",
            "option_d": "Stephen Hawking",
            "correct_answer": "B"
        },
        {
            "question_text": "What is 12 × 12?",
            "option_a": "124",
            "option_b": "134",
            "option_c": "144",
            "option_d": "154",
            "correct_answer": "C"
        },
        {
            "question_text": "Which animal is known as the King of Jungle?",
            "option_a": "Tiger",
            "option_b": "Lion",
            "option_c": "Elephant",
            "option_d": "Bear",
            "correct_answer": "B"
        },
        {
            "question_text": "How many colors are in a rainbow?",
            "option_a": "5",
            "option_b": "6",
            "option_c": "7",
            "option_d": "8",
            "correct_answer": "C"
        },
        {
            "question_text": "What is the national bird of India?",
            "option_a": "Sparrow",
            "option_b": "Peacock",
            "option_c": "Parrot",
            "option_d": "Eagle",
            "correct_answer": "B"
        }
    ]
    
    for q_data in questions:
        question = Question(**q_data)
        db.add(question)
    
    db.commit()
    print(f"Added {len(questions)} questions successfully!")
    
    db.close()

if __name__ == "__main__":
    add_sample_questions()
