def run_quiz():
    print("Welcome to the 'KNOWLEDGE QUIZ'")
    playing = input("Are you interested to play a quiz? ")

    if playing.lower() != "yes":
        print("Maybe next time.")
        return

    score = 0

    questions = [
        ("What does CPU stand for?", "central processing unit"),
        ("What is the capital of India?", "new delhi"),
        ("Which planet is known as the Red Planet?", "mars"),
        ("How many days are there in a leap year?", "366"),
        ("What is the largest ocean on Earth?", "pacific ocean"),
        ("Who is the Father of the Nation (India)?", "mahatma gandhi"),
        ("What is the national animal of India?", "bengal tiger"),
    ]

    for i, (question, correct_answer) in enumerate(questions, start=1):
        answer = input(f"{i}. {question} ")
        if answer.lower() == correct_answer:
            print("Correct")
            score += 1
        else:
            print("Incorrect")

    print("\nCongratulations! You completed the quiz.")
    print(f"You got {score} out of {len(questions)} correct.")
    print(f"Score: {(score / len(questions)) * 100:.2f}%")

if __name__ == "__main__":
    run_quiz()
