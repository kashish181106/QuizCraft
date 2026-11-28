# QuizCraft: Flashcard & Quiz Trainer

## About the Project

QuizCraft is a beginner-friendly Python quiz application that allows users to test their knowledge through different quiz decks. It supports multiple-choice and typed-answer questions and saves player progress using JSON files.

## Features

- Provides separate Python and DSA quiz decks.
- Contains 10 questions in each deck.
- Supports multiple-choice and typed-answer questions.
- Allows users to choose the number of questions per attempt.
- Displays questions in random order.
- Checks answers and displays correct answers for incorrect attempts.
- Calculates the final score.
- Saves player results automatically in a JSON file.
- Maintains separate progress for different players.
- Displays total attempts and best score for each deck.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Classes and Objects
- JSON File Handling
- Lists and Dictionaries
- Functions and Loops
- Random Module

## Project Structure

```text
QuizCraft/
│
├── main.py
├── models.py
├── storage.py
├── decks.json
├── progress.json
├── questions.txt
└── README.md
```

## File Description

- **main.py:** Handles the main menu, quiz execution and player interaction.
- **models.py:** Contains Question, Deck and QuizSession classes.
- **storage.py:** Handles loading decks and saving player progress.
- **decks.json:** Stores Python and DSA quiz questions.
- **progress.json:** Stores player quiz history and scores.
- **questions.txt:** Contains the original Week 1 quiz questions.

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Make sure Python is installed.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

## How to Play

1. Enter your name.
2. Select Play Quiz.
3. Choose Python or DSA.
4. Select how many questions you want to attempt.
5. Answer the questions.
6. View your score.
7. Select View My Stats to check your progress.

## Developer

Created as part of the SkillMe Python Development Internship.