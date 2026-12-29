
import random
import ollama
import json

# QUESTION BANK
questions = {

    "Python": {
        "Beginner": [
            "What is Python?",
            "What is a variable?",
            "What are data types in Python?",
            "What is a list?",
            "What is a tuple?",
            "What is a dictionary?",
            "What is a set?",
            "What is a string?",
            "What is type casting?",
            "What is indentation in Python?",
            "What is a comment?",
            "What is the difference between = and ==?",
            "What is a conditional statement?",
            "What is a loop?",
            "What is a function?"
        ],

        "Intermediate": [
            "What is the difference between a list and a tuple?",
            "What are Python functions?",
            "What is list comprehension?",
            "What is the difference between append() and extend()?",
            "What are *args and **kwargs?",
            "What is exception handling?",
            "What is the difference between break and continue?",
            "What is a lambda function?",
            "What are Python modules?",
            "What is the difference between local and global variables?",
            "What is inheritance?",
            "What is polymorphism?",
            "What is a dictionary method?",
            "What is file handling?",
            "What is the difference between shallow copy and deep copy?"
        ],

        "Advanced": [
            "Explain Python decorators.",
            "What are Python generators?",
            "What is an iterator?",
            "What is the difference between an iterator and an iterable?",
            "Explain the Global Interpreter Lock (GIL).",
            "What are Python closures?",
            "What is a context manager?",
            "Explain the concept of metaclasses.",
            "What is the difference between multiprocessing and multithreading?",
            "What is a memory leak?",
            "How does garbage collection work in Python?",
            "What are Python magic methods?",
            "Explain asynchronous programming in Python.",
            "What is a Python descriptor?",
            "How does Python manage memory?"
        ]
    },

    "C++": {
        "Beginner": [
            "What is C++?",
            "What is a variable?",
            "What are data types in C++?",
            "What is a keyword?",
            "What is a constant?",
            "What is an operator?",
            "What is a loop?",
            "What is an array?",
            "What is a function?",
            "What is a pointer?",
            "What is a reference variable?",
            "What is a class?",
            "What is an object?",
            "What is a constructor?",
            "What is a destructor?"
        ],

        "Intermediate": [
            "What is inheritance?",
            "What is polymorphism?",
            "What is encapsulation?",
            "What is abstraction?",
            "What is function overloading?",
            "What is operator overloading?",
            "What is function overriding?",
            "What is a virtual function?",
            "What is a friend function?",
            "What is a static member?",
            "What is the difference between a pointer and a reference?",
            "What is the difference between struct and class?",
            "What is exception handling in C++?",
            "What are access specifiers?",
            "What is the difference between stack and heap memory?"
        ],

        "Advanced": [
            "Explain virtual functions and runtime polymorphism.",
            "What is a pure virtual function?",
            "What is an abstract class?",
            "Explain the diamond problem in inheritance.",
            "What is a virtual destructor?",
            "What are templates in C++?",
            "What is template specialization?",
            "What is the Standard Template Library (STL)?",
            "Explain smart pointers.",
            "What is RAII?",
            "What is move semantics?",
            "What is the difference between deep copy and shallow copy?",
            "What are lambda expressions in C++?",
            "Explain multithreading in C++.",
            "What is the difference between compile-time and runtime polymorphism?"
        ]
    },

    "DBMS": {
        "Beginner": [
            "What is a database?",
            "What is DBMS?",
            "What is a table?",
            "What is a row?",
            "What is a column?",
            "What is a primary key?",
            "What is a foreign key?",
            "What is SQL?",
            "What is a query?",
            "What is a record?",
            "What is a database schema?",
            "What is a NULL value?",
            "What is a unique key?",
            "What is a candidate key?",
            "What is data redundancy?"
        ],

        "Intermediate": [
            "What is normalization?",
            "What is the difference between SQL and NoSQL?",
            "What are ACID properties?",
            "What is a database transaction?",
            "What is an index?",
            "What is a join?",
            "Explain inner join and outer join.",
            "What is the difference between DELETE and TRUNCATE?",
            "What is the difference between WHERE and HAVING?",
            "What is a view?",
            "What is a stored procedure?",
            "What is a trigger?",
            "What is functional dependency?",
            "What are the different normal forms?",
            "What is concurrency control?"
        ],

        "Advanced": [
            "Explain database transactions in detail.",
            "What is two-phase commit?",
            "What is three-phase commit?",
            "Explain deadlock in DBMS.",
            "What is query optimization?",
            "What is serializability?",
            "What is shadow paging?",
            "What is database recovery?",
            "What is distributed DBMS?",
            "What is database replication?",
            "What is partitioning in databases?",
            "Explain clustered and non-clustered indexes.",
            "What is a materialized view?",
            "What is the difference between optimistic and pessimistic locking?",
            "Explain database isolation levels."
        ]
    },

    "AIML": {
        "Beginner": [
            "What is Artificial Intelligence?",
            "What is Machine Learning?",
            "What is Deep Learning?",
            "What is an AI model?",
            "What is a dataset?",
            "What is training data?",
            "What is testing data?",
            "What is supervised learning?",
            "What is unsupervised learning?",
            "What is classification?",
            "What is regression?",
            "What is a neural network?",
            "What is an algorithm?",
            "What is data preprocessing?",
            "What is feature selection?"
        ],

        "Intermediate": [
            "What is the difference between AI and ML?",
            "What is the difference between supervised and unsupervised learning?",
            "What is reinforcement learning?",
            "What is overfitting?",
            "What is underfitting?",
            "What is the bias-variance tradeoff?",
            "What is a confusion matrix?",
            "What are precision and recall?",
            "What is the KNN algorithm?",
            "What is a decision tree?",
            "What is the K-Means algorithm?",
            "What is feature extraction?",
            "What is dimensionality reduction?",
            "What is cross-validation?",
            "What is gradient descent?"
        ],

        "Advanced": [
            "Explain the working of a neural network.",
            "What is backpropagation?",
            "Explain convolutional neural networks.",
            "What are recurrent neural networks?",
            "What is the Transformer architecture?",
            "What is attention in deep learning?",
            "Explain Support Vector Machines.",
            "What is ensemble learning?",
            "What is the difference between bagging and boosting?",
            "What is transfer learning?",
            "What is natural language processing?",
            "What is generative AI?",
            "What is a Generative Adversarial Network?",
            "What is regularization in machine learning?",
            "How do you evaluate a machine learning model?"
        ]
    },

    "HR": {
        "Beginner": [
            "Tell me about yourself.",
            "What are your strengths?",
            "What are your weaknesses?",
            "Why do you want this opportunity?",
            "What are your hobbies?",
            "What motivates you?",
            "What are your career goals?",
            "How would you describe yourself?",
            "Why did you choose your field?",
            "What do you know about our organization?",
            "Are you comfortable working in a team?",
            "How do you manage your time?",
            "What is your biggest achievement?",
            "How do you handle feedback?",
            "Why should we select you?"
        ],

        "Intermediate": [
            "How do you handle challenges?",
            "Describe a time you worked in a team.",
            "How do you manage multiple tasks?",
            "How do you handle disagreements?",
            "Tell me about a mistake you learned from.",
            "How do you respond to criticism?",
            "What makes you different from other candidates?",
            "How do you handle pressure?",
            "Describe a situation where you showed leadership.",
            "How do you adapt to new environments?",
            "What would you do if you missed a deadline?",
            "How do you approach problem-solving?",
            "What do you expect from a team leader?",
            "How do you stay motivated?",
            "Where do you see yourself in five years?"
        ],

        "Advanced": [
            "Describe a difficult decision you made.",
            "How would you handle a disagreement in a team?",
            "Tell me about a time you failed and what you learned.",
            "How would you handle an unhappy team member?",
            "Describe a situation where you took initiative.",
            "How would you manage conflicting priorities?",
            "How would you handle an ethical dilemma?",
            "What would you do if you disagreed with your manager?",
            "How would you motivate an underperforming team?",
            "Describe a time you adapted to a major change.",
            "How do you make decisions with limited information?",
            "How would you handle an unexpected project setback?",
            "What does professional success mean to you?",
            "How would you resolve a conflict between two teammates?",
            "Why should we choose you over other candidates?"
        ]
    }
}


# GENERATE ONE QUESTION
def generate_question(subject, level):
    return random.choice(questions[subject][level])


# GENERATE MULTIPLE QUESTIONS
def generate_questions(subject, level):
    return random.sample(questions[subject][level], 5)


# BASIC ANSWER EVALUATION
def evaluate_answer(answer, question):

    answer = answer.lower()

    keywords = question.lower().replace("?", "").split()

    common_words = [
        "what", "is", "are", "the", "a", "an",
        "in", "of", "and", "explain", "how",
        "does", "do", "difference", "between"
    ]

    important_words = [
        word for word in keywords
        if word not in common_words
    ]

    matched_words = 0

    for word in important_words:
        if word in answer:
            matched_words += 1

    if len(answer.split()) < 5:
        return 1, "Your answer is too short. Try explaining more."

    elif matched_words >= 2:
        return 3, "Good answer! You included relevant concepts."

    elif matched_words >= 1:
        return 2, "Good attempt! Add more relevant technical details."

    else:
        return 1, "Your answer may be missing important concepts. Try again."


# AI ANSWER EVALUATION
def evaluate_answer_ai(answer, question, subject):

    if len(answer.strip()) < 5:
        return {
            "score": 0,
            "feedback": "Your answer is too short. Please explain more.",
            "missing_points": "Add relevant technical concepts.",
            "improved_answer": "Try writing a more detailed answer."
        }

    prompt = f"""
You are a professional interviewer. Evaluate the student's answer fairly.

Subject: {subject}
Interview Question: {question}
Student Answer: {answer}

Rules:
1. Give a score from 0 to 5.
2. Check technical correctness and relevance.
3. Do not expect exact textbook wording.
4. Give partial marks for partially correct answers.
5. Do not give full marks for incorrect information.
6. Keep feedback short and use simple English.

Return ONLY valid JSON in this format:
{{
    "score": 0,
    "feedback": "Short feedback about the answer",
    "missing_points": "Important points the student missed",
    "improved_answer": "A better version of the answer in simple words"
}}
"""

    try:
        client = ollama.Client(
            host="http://127.0.0.1:11434",
            timeout=60
        )

        response = client.chat(
            model="llama3.2:3b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            format="json",
            options={
                "temperature": 0.2,
                "num_predict": 180
            },
            keep_alive="10m"
        )

        result = json.loads(response["message"]["content"])

        required_keys = [
            "score",
            "feedback",
            "missing_points",
            "improved_answer"
        ]

        for key in required_keys:
            if key not in result:
                raise ValueError(f"AI response is missing: {key}")

        result["score"] = max(
            0, min(5, int(result["score"]))
        )

        return result

    except Exception as e:

        print("AI Evaluation Error:", repr(e))

        score, basic_feedback = evaluate_answer(answer, question)

        return {
            "score": score,
            "feedback": "Basic offline evaluation: " + basic_feedback,
            "missing_points": "Detailed AI evaluation is unavailable because the AI service could not be reached. This basic check cannot identify all missing technical concepts.",
            "improved_answer": answer.strip()
        }


# GENERATE COMPLETE INTERVIEW SUMMARY
def generate_interview_summary(subject, level, questions, answers, scores):

    interview_data = ""

    for i in range(len(questions)):
        interview_data += f"""
Question: {questions[i]}
Answer: {answers[i]}
Score: {scores[i]}/5
"""

    prompt = f"""
You are a professional interviewer. Review this student's complete interview.

Subject: {subject}
Difficulty: {level}

Interview details:
{interview_data}

Give an overall review in simple English. Keep each section concise.

Return ONLY valid JSON in this format:
{{
    "overall_summary": "A short overall performance review",
    "strengths": "The student's main strengths",
    "improvements": "The main areas that need improvement",
    "recommendation": "What the student should practise next"
}}
"""

    try:
        client = ollama.Client(
            host="http://127.0.0.1:11434",
            timeout=60
        )

        response = client.chat(
            model="llama3.2:3b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            format="json",
            options={
                "temperature": 0.2,
                "num_predict": 180
            },
            keep_alive="10m"
        )

        result = json.loads(response["message"]["content"])

        required_keys = [
            "overall_summary",
            "strengths",
            "improvements",
            "recommendation"
        ]

        for key in required_keys:
            if key not in result:
                raise ValueError(f"AI response is missing: {key}")

        return result

    except Exception as e:

        print("AI Summary Error:", repr(e))

        return {
            "overall_summary": "Your interview has been completed. Review your individual scores and feedback.",
            "strengths": "You attempted all the interview questions.",
            "improvements": "Practise the concepts where you received lower scores.",
            "recommendation": "Revise the subject topics and try another mock interview."
        }








