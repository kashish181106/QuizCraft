# QuizCraft: Flashcard & Quiz Trainer

## About the Project

QuizCraft is a beginner-friendly Python quiz application that allows users to test and improve their knowledge through different quiz decks. It supports multiple-choice and typed-answer questions, fetches new questions from the Open Trivia Database API, and saves player progress using JSON files.

## Features

### Quiz System
- Provides separate Python and DSA quiz decks.
- Supports multiple-choice and typed-answer questions.
- Allows users to choose the number of questions per attempt.
- Displays questions in random order.
- Checks answers and displays correct answers for incorrect attempts.
- Calculates and displays the final score.

### Player Progress Tracking
- Saves player results automatically using JSON.
- Maintains separate progress for different players.
- Tracks total attempts and best scores for each deck.
- Stores quiz attempt history.

### Online Quiz (Week 3)
- Fetches fresh questions using the Open Trivia Database API.
- Allows users to select the number of online questions.
- Supports Easy, Medium, and Hard difficulty levels.
- Displays multiple-choice questions with shuffled options.
- Automatically decodes HTML entities in API questions and answers.
- Handles API errors, network issues, and request timeouts.
- Saves online quiz results in player progress.
- Allows users to save online quiz rounds as new decks for offline practice.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Classes and Objects
- JSON File Handling
- REST API Integration
- Open Trivia Database API
- Requests Library
- HTML Entity Decoding
- Lists and Dictionaries
- Functions and Loops
- Random Module
- Exception Handling

## Project Structure

```text
QuizCraft/
│
├── main.py
├── models.py
├── storage.py
├── api.py
├── decks.json
├── progress.json
├── questions.txt
├── README.md
└── .gitignore
```

## File Description

- **main.py:** Handles the main menu, quiz execution, online quiz functionality, and player interaction.
- **models.py:** Contains Question, Deck, and QuizSession classes.
- **storage.py:** Handles loading quiz decks, saving new decks, and managing player progress.
- **api.py:** Connects to the Open Trivia Database API, fetches questions, processes responses, and handles API errors.
- **decks.json:** Stores Python, DSA, and user-saved quiz decks.
- **progress.json:** Stores player quiz history, scores, and statistics.
- **questions.txt:** Contains the original Week 1 quiz questions.
- **.gitignore:** Specifies files and folders that should not be tracked by Git.

## Installation

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Make sure Python is installed.
4. Install the required library:

```bash
pip install requests
```

## How to Run

Open the terminal in the project folder and execute:

```bash
python main.py
```

## How to Play

1. Enter your name.
2. Choose an option from the main menu.

### Play Quiz
- Select a local quiz deck such as Python or DSA.
- Choose the number of questions.
- Answer the questions and view your score.

### View My Stats
- Check your total attempts.
- View your best scores.
- Track your quiz performance.

### Online Quiz
- Select the Online Quiz option.
- Enter the number of questions.
- Choose a difficulty level: Easy, Medium, or Hard.
- Answer the fetched questions.
- View your final score.
- Choose whether to save the online round as a new deck.
- Play the saved deck later in offline mode.

## API Used

**Open Trivia Database (OpenTDB)**

Website: https://opentdb.com/

API Endpoint:

```text
https://opentdb.com/api.php
```

The application uses the OpenTDB API to fetch multiple-choice quiz questions in JSON format.

## Developer

Created by Kashish as part of the SkillMe Python Development Internship.
