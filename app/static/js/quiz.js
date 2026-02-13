let questions = [];
let currentQuestionIndex = 0;
let correctAnswers = 0;
let userAnswers = [];

const token = localStorage.getItem('token');
if (!token) {
    window.location.href = '/';
}

async function loadQuestions() {
    try {
        const response = await fetch('/quiz/questions');
        const data = await response.json();
        
        questions = data.slice(0,25);
        document.getElementById('totalQuestions').textContent = questions.length;
        
        if (questions.length > 0) {
            currentQuestionIndex = 0;
            correctAnswers = 0;
            userAnswers = [];
            displayQuestion();
        } else {
            alert('No questions available');
        }
    } catch (error) {
        console.error('Error loading questions:', error);
        alert('Error loading questions');
    }
}

function displayQuestion() {

    const question = questions[currentQuestionIndex];
    
    document.getElementById('currentQuestion').textContent = currentQuestionIndex + 1;
    
    document.getElementById('questionText').textContent = question.question_text;
    
    const optionsContainer = document.getElementById('optionsContainer');
    optionsContainer.innerHTML = '';
    
    const options = [
        { label: 'A', text: question.option_a },
        { label: 'B', text: question.option_b },
        { label: 'C', text: question.option_c },
        { label: 'D', text: question.option_d }
    ];
    
    options.forEach(option => {
        const div = document.createElement('div');
        div.className = 'option';
        div.textContent = `${option.label}. ${option.text}`;
        div.onclick = () => selectAnswer(option.label, div);
        optionsContainer.appendChild(div);
    });
    

    document.getElementById('feedback').style.display = 'none';

    document.getElementById('nextBtn').style.display = 'none';
    document.getElementById('submitBtn').style.display = 'none';
}

async function selectAnswer(selectedOption, selectedDiv) {
    const options = document.querySelectorAll('.option');
    options.forEach(opt => {
        opt.classList.add('disabled');
        opt.onclick = null;
    });
    
    selectedDiv.classList.add('selected');
    
    const question = questions[currentQuestionIndex];
    
    try {
        const response = await fetch('/quiz/check-answer', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({
                question_id: question.id,
                selected_answer: selectedOption
            })
        });
        
        const result = await response.json();
        
        const feedback = document.getElementById('feedback');
        feedback.style.display = 'block';
        
        if (result.is_correct) {
            selectedDiv.classList.add('correct');
            feedback.className = 'feedback success';
            feedback.innerHTML = '✅ ' + result.message;
            correctAnswers++;
            
            document.getElementById('correctCount').textContent = correctAnswers;
        } else {
            selectedDiv.classList.add('wrong');
            feedback.className = 'feedback error';
            feedback.innerHTML = `❌ ${result.message}<br>Correct answer: ${result.correct_answer}`;
            
            options.forEach(opt => {
                const optionLetter = opt.textContent.charAt(0);
                if (optionLetter === result.correct_answer) {
                    opt.classList.add('correct');
                }
            });
        }
        
        userAnswers.push({
            question_id: question.id,
            selected: selectedOption,
            correct: result.correct_answer,
            is_correct: result.is_correct
        });
        
        if (currentQuestionIndex < questions.length - 1) {
            document.getElementById('nextBtn').style.display = 'inline-block';
        } else {
            document.getElementById('submitBtn').style.display = 'inline-block';
        }
        
    } catch (error) {
        console.error('Error checking answer:', error);
        alert('Error checking answer');
    }
}

function nextQuestion() {
    if(currentQuestionIndex < questions.length - 1){
        currentQuestionIndex++;
        displayQuestion();
    }
}

async function submitQuiz() {
    const totalQuestions = questions.length;
    const wrongAnswers = totalQuestions - correctAnswers;
    const percentage = Math.round((correctAnswers / totalQuestions) * 100);
    
    const result = {
        total: totalQuestions,
        correct: correctAnswers,
        wrong: wrongAnswers,
        percentage: percentage
    };
    
    localStorage.setItem('quizResult', JSON.stringify(result));
    
    try {
        await fetch('/quiz/submit-result', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({
                user_id: 1,
                correct_answers: correctAnswers,
                total_questions: totalQuestions
            })
        });
    } catch (error) {
        console.error('Error saving result:', error);
    }
    
    window.location.href = '/result';
}

loadQuestions();