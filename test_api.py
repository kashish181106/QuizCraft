
from api import fetch_questions


def test_api_json_conversion(monkeypatch):

    sample_data = {
        "response_code": 0,
        "results": [
            {
                "question": "What does &quot;HTML&quot; stand for?",
                "correct_answer": "HyperText Markup Language",
                "incorrect_answers": [
                    "HighText Machine Language",
                    "Hyper Tool Multi Language",
                    "Home Tool Markup Language"
                ]
            }
        ]
    }

    class MockResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return sample_data

    def mock_get(*args, **kwargs):
        return MockResponse()

    monkeypatch.setattr("api.requests.get", mock_get)

    questions = fetch_questions(1)

    assert questions is not None
    assert len(questions) == 1

    question = questions[0]

    assert question.text == 'What does "HTML" stand for?'
    assert len(question.choices) == 4

    correct_choice = question.choices[ord(question.answer) - 65]

    assert correct_choice == "B. HyperText Markup Language" or correct_choice == "A. HyperText Markup Language" or correct_choice == "C. HyperText Markup Language" or correct_choice == "D. HyperText Markup Language"
