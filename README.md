
# AI Mock Interviewer 🎯

An AI-powered mock interview application that helps students practice technical and HR interviews, evaluate their answers, and improve their interview skills.

## Features

- Supports Python, C++, DBMS, AIML and HR interviews.
- Three difficulty levels: Beginner, Intermediate and Advanced.
- Generates 5 random questions per interview.
- AI-based answer evaluation.
- Scores answers out of 5.
- Provides feedback, missing concepts and improved answers.
- Generates an overall interview summary.
- Saves interview records using SQLite.
- View previous interviews in Interview History.

## Technologies Used

- Python
- Streamlit
- Ollama (Llama 3.2:3B)
- SQLite

## Installation and Setup

1. Clone this repository:

   git clone YOUR_GITHUB_REPOSITORY_LINK

2. Open the project folder:

   cd ai_mock_interviewer

3. Install dependencies:

   pip install -r requirements.txt

4. Make sure Ollama is installed and the model is available:

   ollama pull llama3.2:3b

5. Run the application:

   python -m streamlit run app.py

## Project Structure

ai_mock_interviewer/
- app.py
- ai_interviewer.py
- database.py
- requirements.txt
- README.md

## Purpose

This project was developed to help students prepare for interviews through AI-powered practice, instant feedback and performance analysis.
