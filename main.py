
from models import QuizSession, Deck
from storage import (
    load_decks,
    load_progress,
    save_progress,
    save_deck
)
from api import fetch_questions


def show_menu():
    print("\n===== QUIZCRAFT =====")
    print("1. Play Quiz")
    print("2. View My Stats")
    print("3. Online Quiz")
    print("4. Quit")


def save_result(player_name, deck_name, result, progress):
    player_data = progress.setdefault(player_name, {})
    deck_history = player_data.setdefault(deck_name, [])

    deck_history.append(result)

    save_progress(progress)

    print("\nYour result has been saved!")


def play_quiz(player_name, decks, progress):
    print("\nAvailable Decks:")

    for index, deck in enumerate(decks, start=1):
        print(f"{index}. {deck.name}")

    try:
        choice = int(input("\nChoose a deck: "))

        if choice < 1 or choice > len(decks):
            print("Invalid deck choice!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    selected_deck = decks[choice - 1]

    session = QuizSession(selected_deck)
    result = session.run()

    if result:
        save_result(
            player_name,
            selected_deck.name,
            result,
            progress
        )


def online_quiz(player_name, decks, progress):

    print("\n===== ONLINE QUIZ =====")

    # Ask for number of questions
    try:
        amount = int(input("How many questions do you want? "))

        if amount < 1 or amount > 50:
            print("Please choose between 1 and 50 questions.")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    # Ask for difficulty
    print("\nSelect Difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty_options = {
        "1": "easy",
        "2": "medium",
        "3": "hard"
    }

    difficulty_choice = input("Enter your choice: ").strip()

    if difficulty_choice not in difficulty_options:
        print("Invalid difficulty choice!")
        return

    difficulty = difficulty_options[difficulty_choice]

    # Fetch questions from API
    print("\nFetching online questions...")

    questions = fetch_questions(amount, difficulty)

    # Handle API failure with local fallback
    if not questions:
        print("\nUnable to start online quiz.")

        if not decks:
            print("No local decks available for fallback.")
            return

        fallback = input(
            "Would you like to play a local quiz instead? (yes/no): "
        ).strip().lower()

        if fallback == "yes":
            play_quiz(player_name, decks, progress)

        return

    # Convert Question objects into dictionaries
    question_data = [
        {
            "text": question.text,
            "answer": question.answer,
            "choices": question.choices
        }
        for question in questions
    ]

    deck_name = f"Online {difficulty.title()} Quiz"

    online_deck = Deck(deck_name, question_data)

    print("\nOnline questions loaded successfully!")

    # Start online quiz
    session = QuizSession(online_deck)
    result = session.run(amount)

    if not result:
        return

    # Save player progress
    save_result(
        player_name,
        online_deck.name,
        result,
        progress
    )

    # Ask whether to save online round as a deck
    save_choice = input(
        "\nWould you like to save this online round as a new deck? (yes/no): "
    ).strip().lower()

    if save_choice == "yes":

        custom_name = input("Enter a name for your new deck: ").strip()

        if not custom_name:
            print("Deck name cannot be empty!")
            return

        online_deck.name = custom_name

        if save_deck(online_deck):
            decks.append(online_deck)


def view_stats(player_name, progress):

    player_data = progress.get(player_name, {})

    if not player_data:
        print("\nNo quiz attempts found yet!")
        return

    print(f"\n===== STATS FOR {player_name} =====")

    for deck_name, attempts in player_data.items():

        if not attempts:
            continue

        total_attempts = len(attempts)

        best_attempt = max(
            attempts,
            key=lambda attempt: (
                attempt["score"] / attempt["total"]
                if attempt["total"] > 0 else 0
            )
        )

        best_percentage = (
            best_attempt["score"] / best_attempt["total"] * 100
            if best_attempt["total"] > 0 else 0
        )

        print(f"\nDeck: {deck_name}")
        print(f"Total Attempts: {total_attempts}")

        print(
            f"Best Score: {best_attempt['score']}/"
            f"{best_attempt['total']}"
        )

        print(f"Best Percentage: {best_percentage:.1f}%")

        print("\nAttempt History:")

        for index, attempt in enumerate(attempts, start=1):

            percentage = (
                attempt["score"] / attempt["total"] * 100
                if attempt["total"] > 0 else 0
            )

            print(
                f"Attempt {index}: "
                f"{attempt['score']}/{attempt['total']} "
                f"({percentage:.1f}%)"
            )

            print(f"Date: {attempt['date']}")


def main():

    print("===== Welcome to QuizCraft =====")

    player_name = input("Enter your name: ").strip()

    if not player_name:
        print("Name cannot be empty!")
        return

    decks = load_decks()
    progress = load_progress()

    while True:

        show_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            play_quiz(player_name, decks, progress)

        elif choice == "2":
            view_stats(player_name, progress)

        elif choice == "3":
            online_quiz(player_name, decks, progress)

        elif choice == "4":
            print("\nThank you for playing QuizCraft!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
