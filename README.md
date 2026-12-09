
# 🎯 QuizCraft – Personal Quiz & Learning Platform

A web-based quiz application built with Python and Flask that helps users test their knowledge, practice different subjects, and track their learning progress.

QuizCraft combines locally stored quiz decks with fresh questions fetched from the Open Trivia Database API. It also provides user authentication, personalized statistics, and a responsive web interface.

---

## 🚀 Features

### 🔐 User Authentication
- User registration and login system.
- Secure password hashing using Werkzeug.
- Individual user sessions.
- Logout functionality.
- SQLite database for storing user accounts.

### 📚 Local Quiz System
- Separate Python and DSA quiz decks.
- Multiple-choice and typed-answer questions.
- Randomized question order.
- One question displayed at a time.
- Automatic answer checking.
- Final score and incorrect-answer review.

### 🌐 Online Quiz System
- Fetches fresh questions using the Open Trivia Database API.
- Supports multiple quiz categories.
- Easy, Medium, and Hard difficulty levels.
- Custom question selection (5–20 questions).
- Randomized answer options.
- HTML entity decoding.
- Handles network errors and request timeouts.

### 📊 Personal Statistics
- Saves quiz attempts automatically.
- Tracks scores for individual users.
- Maintains quiz attempt history.
- Displays personal quiz performance.

### 🎨 Web Interface
- Flask-powered web application.
- Responsive dashboard.
- Login and registration pages.
- Interactive quiz interface.
- Result and statistics pages.
- Custom CSS styling.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application framework |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| SQLite | User account database |
| JSON | Quiz decks and progress storage |
| Requests | API integration |
| OpenTDB API | Online quiz questions |
| Werkzeug | Password hashing |
| Pytest | Automated testing |
| Git & GitHub | Version control |

---

## 📂 Project Structure

```text
QuizCraft/
│
├── app.py
├── main.py
├── models.py
├── storage.py
├── auth.py
├── api.py
│
├── decks.json
├── progress.json
├── questions.txt
├── users.db
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── online_setup.html
│   ├── play.html
│   ├── result.html
│   └── stats.html
│
├── static/
│   └── style.css
│
├── test_api.py
├── test_models.py
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kashish181106/QuizCraft.git
```

### 2. Open the Project Folder

```bash
cd QuizCraft
```

### 3. Install Dependencies

```bash
pip install flask requests pytest
```

### 4. Run the Application

```bash
python -m flask --app app run --debug
```

### 5. Open QuizCraft

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

Register a new account and log in to start using QuizCraft.

---

## 🎮 How to Use

### 1. Register and Login
- Create an account using a username, email, and password.
- Log in to access your personal dashboard.

### 2. Play Local Quizzes
- Select an available quiz deck.
- Answer questions one at a time.
- View your final score and incorrect answers.

### 3. Play Online Quizzes
- Open the Online Quiz section.
- Select a category.
- Choose Easy, Medium, or Hard.
- Select the number of questions.
- Start the quiz and answer the fetched questions.

### 4. View Personal Statistics
- Open My Statistics.
- Review previous quiz attempts.
- Track scores and performance.

### 5. Logout
- Securely end your current session using the Logout option.

---

## 🧪 Running Tests

QuizCraft includes automated tests using pytest.

Run the test suite:

```bash
python -m pytest -v
```

The tests cover:
- API response processing.
- HTML entity decoding.
- Typed-answer validation.
- Multiple-choice answer validation.
- Quiz deck loading.

The API test uses a mocked response, so it does not require a real API request.

---

## 🌍 API Integration

**Open Trivia Database (OpenTDB)**

Website: https://opentdb.com/

API Endpoint:

```text
https://opentdb.com/api.php
```

QuizCraft uses the OpenTDB REST API to retrieve multiple-choice questions in JSON format.

---

## 💡 Learning Outcomes

Through QuizCraft, I worked with:

- Python Object-Oriented Programming.
- Flask routing and web development.
- User authentication and session management.
- SQLite database operations.
- JSON file handling and data persistence.
- REST API integration.
- Exception handling.
- HTML and CSS.
- Automated testing with pytest.
- Git and GitHub.

---

## 👩‍💻 Developer

**Kashish**

Developed as part of the SkillMe Python Development Internship.

GitHub Repository:  
https://github.com/kashish181106/QuizCraft

---

⭐ If you find this project interesting, feel free to explore the repository!
