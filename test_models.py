
from models import Question, Deck
from storage import load_decks


def test_typed_answer_with_spaces_and_case():
    question = Question("What is Python?", "Programming Language")

    assert question.check("  pROGRAMMING lANGUAGE  ") is True


def test_wrong_answer():
    question = Question("What is Python?", "Programming Language")

    assert question.check("Java") is False


def test_mcq_answer():
    question = Question(
        "Which is a programming language?",
        "B",
        ["A. HTML", "B. Python", "C. CSS", "D. SQL"]
    )

    assert question.check("b") is True


def test_load_decks():
    decks = load_decks()

    assert len(decks) > 0
    assert isinstance(decks[0], Deck)
    assert len(decks[0].questions) > 0
