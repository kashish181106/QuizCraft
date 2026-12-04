
from datetime import datetime
import random


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices

    def check(self, user_answer):
        if self.choices:
            return user_answer.strip().upper() == self.answer.upper()

        return user_answer.strip().lower() == self.answer.strip().lower()


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = [
            Question(
                question["text"],
                question["answer"],
                question.get("choices")
            )
            for question in questions
        ]


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    def run(self, count=None):
        all_questions = self.deck.questions

        print(f"\nTotal available questions: {len(all_questions)}")

        if count is None:
            while True:
                try:
                    count = int(input("How many questions do you want to attempt? "))

                    if 1 <= count <= len(all_questions):
                        break

                    print(f"Choose between 1 and {len(all_questions)}.")

                except ValueError:
                    print("Please enter a valid number!")

        elif not 1 <= count <= len(all_questions):
            print("Invalid question count!")
            return None

        selected_questions = random.sample(all_questions, count)

        score = 0
        total = len(selected_questions)

        print(f"\nStarting {self.deck.name} Quiz!")
        print(f"You selected {total} questions.")
        print("-" * 30)

        for index, question in enumerate(selected_questions, start=1):
            print(f"\nQ{index}. {question.text}")

            if question.choices:
                for choice in question.choices:
                    print(choice)

            user_answer = input("Your answer: ")

            if question.check(user_answer):
                print("Correct!")
                score += 1
            else:
                print(f"Incorrect! Correct answer: {question.answer}")

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": total,
            "date": datetime.now().isoformat(timespec="seconds")
        }

        print(f"\nYour Score: {score}/{total}")

        return result
