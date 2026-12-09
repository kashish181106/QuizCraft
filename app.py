

from flask import (
    Flask,
    render_template,
    session,
    redirect,
    url_for,
    request,
    flash
)

from functools import wraps
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import os
import random
import re
import json
import sqlite3

from storage import load_decks, load_progress, save_progress
from auth import (
    initialize_database,
    register_user,
    authenticate_user
)
from api import fetch_questions


# -----------------------------------
# FLASK CONFIGURATION
# -----------------------------------

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "local-development-only-change-me"
)

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "users.db"

initialize_database()


# -----------------------------------
# ONLINE QUIZ DATABASE
# -----------------------------------

def initialize_online_database():

    with sqlite3.connect(DB_PATH) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS online_quizzes (
                user_id INTEGER PRIMARY KEY,
                questions TEXT NOT NULL
            )
        """)


def save_online_questions(user_id, questions):

    questions_data = [
        {
            "text": question.text,
            "answer": question.answer,
            "choices": question.choices
        }
        for question in questions
    ]

    with sqlite3.connect(DB_PATH) as connection:

        connection.execute("""
            INSERT OR REPLACE INTO online_quizzes
            (user_id, questions)
            VALUES (?, ?)
        """, (
            user_id,
            json.dumps(questions_data)
        ))


def load_online_questions(user_id):

    with sqlite3.connect(DB_PATH) as connection:

        row = connection.execute("""
            SELECT questions
            FROM online_quizzes
            WHERE user_id = ?
        """, (user_id,)).fetchone()

    if row:
        return json.loads(row[0])

    return []


initialize_online_database()


# -----------------------------------
# ONLINE QUIZ CATEGORIES
# -----------------------------------

CATEGORIES = {
    "General Knowledge": 9,
    "Books": 10,
    "Film": 11,
    "Music": 12,
    "Science & Nature": 17,
    "Computers": 18,
    "Mathematics": 19,
    "Sports": 21,
    "Geography": 22,
    "History": 23,
    "Art": 25,
    "Celebrities": 26,
    "Animals": 27,
    "Vehicles": 28,
    "Anime & Manga": 31,
    "Cartoons": 32
}


# -----------------------------------
# LOGIN REQUIRED DECORATOR
# -----------------------------------

def login_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:

            flash("Please login to continue.", "warning")

            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return wrapper


# -----------------------------------
# HOME PAGE
# -----------------------------------

@app.route("/")
def home():

    if "user_id" not in session:
        return redirect(url_for("login"))

    decks = load_decks()

    return render_template(
        "index.html",
        decks=decks,
        username=session.get("player_name")
    )


# -----------------------------------
# REGISTER PAGE
# -----------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if "user_id" in session:
        return redirect(url_for("home"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get(
            "confirm_password", ""
        )

        if len(username) < 3:

            flash(
                "Username must contain at least 3 characters.",
                "error"
            )

            return redirect(url_for("register"))

        if not re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            email
        ):

            flash("Please enter a valid email address.", "error")

            return redirect(url_for("register"))

        if len(password) < 8:

            flash(
                "Password must contain at least 8 characters.",
                "error"
            )

            return redirect(url_for("register"))

        if password != confirm_password:

            flash("Passwords do not match.", "error")

            return redirect(url_for("register"))

        success = register_user(
            username,
            email,
            password
        )

        if success:

            flash(
                "Account created successfully! Please login.",
                "success"
            )

            return redirect(url_for("login"))

        flash("Username or email already exists.", "error")

        return redirect(url_for("register"))

    return render_template("register.html")


# -----------------------------------
# LOGIN PAGE
# -----------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if "user_id" in session:
        return redirect(url_for("home"))

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        user = authenticate_user(email, password)

        if user:

            session.clear()

            session["user_id"] = user["id"]
            session["player_name"] = user["username"]

            flash("Welcome back to QuizCraft!", "success")

            return redirect(url_for("home"))

        flash("Invalid email or password.", "error")

        return redirect(url_for("login"))

    return render_template("login.html")


# -----------------------------------
# LOGOUT
# -----------------------------------

@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    flash("You have logged out successfully.", "success")

    return redirect(url_for("login"))


# -----------------------------------
# START LOCAL QUIZ
# -----------------------------------

@app.route("/start", methods=["POST"])
@login_required
def start_quiz():

    decks = load_decks()

    if not decks:

        flash("No quiz decks are available.", "warning")

        return redirect(url_for("home"))

    return redirect(
        url_for("play", deck_name=decks[0].name)
    )


# -----------------------------------
# PLAY LOCAL QUIZ
# -----------------------------------

@app.route("/play/<deck_name>", methods=["GET", "POST"])
@login_required
def play(deck_name):

    decks = load_decks()

    deck = next(
        (d for d in decks if d.name == deck_name),
        None
    )

    if deck is None:
        return "Deck not found!", 404

    if request.method == "GET":

        previous_indices = session.get(
            "question_indices", []
        )

        quiz_finished = (
            session.get("result_saved", False)
            or (
                previous_indices
                and session.get("current_index", 0)
                >= len(previous_indices)
            )
        )

        if (
            session.get("deck_name") != deck_name
            or quiz_finished
            or not previous_indices
        ):

            if not deck.questions:
                return "This deck has no questions."

            question_indices = list(
                range(len(deck.questions))
            )

            random.shuffle(question_indices)

            session["quiz_mode"] = "local"
            session["deck_name"] = deck_name
            session["question_indices"] = question_indices
            session["current_index"] = 0
            session["score"] = 0
            session["mistakes"] = []
            session["result_saved"] = False

    indices = session.get("question_indices", [])

    current_index = session.get("current_index", 0)

    if request.method == "POST":

        if session.get("quiz_mode") != "local":
            return redirect(url_for("home"))

        if session.get("deck_name") != deck_name:
            return redirect(url_for("home"))

        if session.get("result_saved", False):
            return redirect(url_for("result"))

        if current_index >= len(indices):
            return redirect(url_for("result"))

        question = deck.questions[
            indices[current_index]
        ]

        answer = request.form.get("answer", "")

        if question.check(answer):

            session["score"] = session.get("score", 0) + 1

        else:

            mistakes = session.get("mistakes", [])

            mistakes.append({
                "question": question.text,
                "correct_answer": question.answer
            })

            session["mistakes"] = mistakes

        session["current_index"] = current_index + 1

        if session["current_index"] >= len(indices):
            return redirect(url_for("result"))

        return redirect(
            url_for("play", deck_name=deck_name)
        )

    if not indices:
        return redirect(url_for("home"))

    if current_index >= len(indices):
        return redirect(url_for("result"))

    question = deck.questions[
        indices[current_index]
    ]

    return render_template(
        "play.html",
        deck=deck,
        question=question,
        question_number=current_index + 1,
        total=len(indices)
    )


# -----------------------------------
# ONLINE QUIZ SETUP
# -----------------------------------

@app.route("/online-quiz", methods=["GET", "POST"])
@login_required
def online_quiz():

    if request.method == "POST":

        category_name = request.form.get("category", "").strip()
        difficulty = request.form.get("difficulty", "").lower()

        try:
            amount = int(request.form.get("amount", 5))
        except (ValueError, TypeError):

            flash("Please enter a valid question count.", "error")

            return redirect(url_for("online_quiz"))

        if category_name not in CATEGORIES:

            flash("Please select a valid category.", "error")

            return redirect(url_for("online_quiz"))

        if difficulty not in ["easy", "medium", "hard"]:

            flash("Please select a valid difficulty.", "error")

            return redirect(url_for("online_quiz"))

        if amount < 5 or amount > 20:

            flash(
                "Choose between 5 and 20 questions.",
                "error"
            )

            return redirect(url_for("online_quiz"))

        category_id = CATEGORIES[category_name]

        questions = fetch_questions(
            amount,
            difficulty,
            category_id
        )

        if not questions:

            flash(
                "Unable to fetch questions. Please check your internet connection or try another selection.",
                "error"
            )

            return redirect(url_for("online_quiz"))

        save_online_questions(
            session["user_id"],
            questions
        )

        session["quiz_mode"] = "online"
        session["deck_name"] = (
            f"Online - {category_name} ({difficulty.title()})"
        )
        session["current_index"] = 0
        session["score"] = 0
        session["mistakes"] = []
        session["result_saved"] = False

        return redirect(url_for("online_play"))

    return render_template(
        "online_setup.html",
        categories=CATEGORIES
    )


# -----------------------------------
# PLAY ONLINE QUIZ
# -----------------------------------

@app.route("/online-play", methods=["GET", "POST"])
@login_required
def online_play():

    if session.get("quiz_mode") != "online":
        return redirect(url_for("home"))

    questions = load_online_questions(
        session["user_id"]
    )

    if not questions:
        flash("Please start a new online quiz.", "warning")
        return redirect(url_for("online_quiz"))

    current_index = session.get("current_index", 0)

    if session.get("result_saved", False):
        return redirect(url_for("result"))

    if current_index >= len(questions):
        return redirect(url_for("result"))

    question_data = questions[current_index]

    from models import Question

    question = Question(
        question_data["text"],
        question_data["answer"],
        question_data["choices"]
    )

    if request.method == "POST":

        answer = request.form.get("answer", "")

        if question.check(answer):

            session["score"] = session.get("score", 0) + 1

        else:

            correct_index = ord(question.answer) - 65

            correct_answer = question.choices[correct_index]

            mistakes = session.get("mistakes", [])

            mistakes.append({
                "question": question.text,
                "correct_answer": correct_answer
            })

            session["mistakes"] = mistakes

        session["current_index"] = current_index + 1

        if session["current_index"] >= len(questions):
            return redirect(url_for("result"))

        return redirect(url_for("online_play"))

    deck = SimpleNamespace(
        name=session.get("deck_name", "Online Quiz")
    )

    return render_template(
        "play.html",
        deck=deck,
        question=question,
        question_number=current_index + 1,
        total=len(questions)
    )


# -----------------------------------
# RESULT PAGE
# -----------------------------------

@app.route("/result")
@login_required
def result():

    score = session.get("score", 0)

    mistakes = session.get("mistakes", [])

    quiz_mode = session.get("quiz_mode", "local")

    if quiz_mode == "online":

        questions = load_online_questions(
            session["user_id"]
        )

        total = len(questions)

    else:

        total = len(
            session.get("question_indices", [])
        )

    deck_name = session.get("deck_name")

    player_name = session.get("player_name")

    if not total or not deck_name or not player_name:
        return redirect(url_for("home"))

    if not session.get("result_saved", False):

        progress = load_progress()

        if player_name not in progress:
            progress[player_name] = {}

        if deck_name not in progress[player_name]:
            progress[player_name][deck_name] = []

        result_data = {
            "deck": deck_name,
            "score": score,
            "total": total,
            "date": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        progress[player_name][deck_name].append(
            result_data
        )

        save_progress(progress)

        session["result_saved"] = True

    return render_template(
        "result.html",
        score=score,
        total=total,
        mistakes=mistakes,
        username=player_name
    )


# -----------------------------------
# PERSONAL STATISTICS
# -----------------------------------

@app.route("/stats")
@login_required
def stats():

    progress = load_progress()

    username = session.get("player_name")

    player_progress = {
        username: progress.get(username, {})
    }

    return render_template(
        "stats.html",
        progress=player_progress,
        username=username
    )


# -----------------------------------
# RUN APPLICATION
# -----------------------------------

if __name__ == "__main__":
    app.run(debug=True)
