
import json
from pathlib import Path
from models import Deck


BASE_DIR = Path(__file__).parent


def load_decks():
    file_path = BASE_DIR / "decks.json"

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return [
        Deck(deck["name"], deck["questions"])
        for deck in data["decks"]
    ]


def load_progress():
    file_path = BASE_DIR / "progress.json"

    if not file_path.exists():
        save_progress({})
        return {}

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_progress(progress):
    file_path = BASE_DIR / "progress.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def save_deck(deck):
    file_path = BASE_DIR / "decks.json"

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    new_deck = {
        "name": deck.name,
        "questions": [
            {
                "text": question.text,
                "answer": question.answer,
                "choices": question.choices
            }
            for question in deck.questions
        ]
    }

    # Check for duplicate deck names
    if any(
        existing["name"].lower() == deck.name.lower()
        for existing in data["decks"]
    ):
        print("A deck with this name already exists!")
        return False

    data["decks"].append(new_deck)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"Deck '{deck.name}' saved successfully!")
    return True
