

import requests
import html
import random

from models import Question


def fetch_questions(amount, difficulty=None, category=None):

    url = "https://opentdb.com/api.php"

    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty.lower()

    if category:
        params["category"] = int(category)

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if data.get("response_code") != 0:
            return None

        questions = []

        for item in data["results"]:

            question_text = html.unescape(
                item["question"]
            )

            correct_answer = html.unescape(
                item["correct_answer"]
            )

            incorrect_answers = [
                html.unescape(answer)
                for answer in item["incorrect_answers"]
            ]

            choices = incorrect_answers + [correct_answer]

            random.shuffle(choices)

            answer_letter = chr(
                65 + choices.index(correct_answer)
            )

            formatted_choices = [
                f"{chr(65 + i)}. {choice}"
                for i, choice in enumerate(choices)
            ]

            question = Question(
                question_text,
                answer_letter,
                formatted_choices
            )

            questions.append(question)

        return questions

    except requests.exceptions.Timeout:
        return None

    except requests.exceptions.RequestException:
        return None

    except (ValueError, KeyError, TypeError):
        return None
