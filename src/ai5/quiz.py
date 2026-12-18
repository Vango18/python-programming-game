"""Python quiz game for the terminal.

Run it with:  python src/ai5/quiz.py

This file uses the three things the website teaches:
  - functions  (def ask_question, def play)
  - loops      (for each question, while asking again)
  - user input (input() + converting / cleaning the text)
"""

QUESTIONS = [
    {"code": 'name = "Ali"\nprint(len(name))', "answer": "3"},
    {"code": "print(10 // 3)", "answer": "3"},
    {"code": "for i in range(3):\n    print(i)", "answer": "0 1 2"},
    {"code": "total = 0\nfor n in [1, 2, 3, 4]:\n    total += n\nprint(total)", "answer": "10"},
    {"code": "def add(a, b):\n    return a + b\nprint(add(2, 3) * 2)", "answer": "10"},
    {"code": "x = '5'   # what input() gives you\nprint(x * 3)", "answer": "555"},
]


def ask_question(number, question):
    """Show one question, read the answer, return True if it is correct."""
    print(f"\nQuestion {number}: what does this print?")
    print("-" * 30)
    print(question["code"])
    print("-" * 30)
    guess = input("Your answer: ").strip()
    # " ".join(...split()) turns "0\n1\n2" or "0  1 2" into "0 1 2"
    return " ".join(guess.split()) == question["answer"]


def ask_yes_no(prompt):
    """Keep asking until the user types y or n."""
    reply = input(prompt).strip().lower()
    while reply not in ("y", "n"):
        reply = input("Please type y or n: ").strip().lower()
    return reply == "y"


def play():
    score = 0
    lives = 3
    for number, question in enumerate(QUESTIONS, start=1):
        if ask_question(number, question):
            score += 10
            print("Correct! +10")
        else:
            lives -= 1
            print(f"Wrong. The answer was: {question['answer']}  (lives left: {lives})")
            if lives == 0:
                print("Out of lives!")
                break
    print(f"\nFinal score: {score}")
    return score


def main():
    print("Welcome to the Python quiz!")
    best = 0
    keep_playing = True
    while keep_playing:
        best = max(best, play())
        print(f"Best score this session: {best}")
        keep_playing = ask_yes_no("Play again? (y/n): ")
    print("Bye!")


if __name__ == "__main__":
    main()
