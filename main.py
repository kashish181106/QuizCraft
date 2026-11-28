
from models import QuizSession
from storage import load_decks, load_progress, save_progress


def show_menu():
    print("\n===== QUIZCRAFT =====")
    print("1. Play Quiz")
    print("2. View My Stats")
    print("3. Quit")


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

    player_data = progress.setdefault(player_name, {})
    deck_history = player_data.setdefault(selected_deck.name, [])

    deck_history.append(result)

    save_progress(progress)

    print("\nYour result has been saved!")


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

        # Find the best attempt using percentage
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
            print("\nThank you for playing QuizCraft!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
