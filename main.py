def ask_question(question, correct_answer):
    """Ask one question and return 1 for a correct answer, otherwise 0."""
    user_answer = input(question + "\\nYour answer: ").strip()

    if user_answer.lower() == correct_answer.lower():
        print("Correct! +1 point\\n")
        return 1
    else:
        print(f"Incorrect. The correct answer is {correct_answer}.\\n")
        return 0


def main():
    print("===== GENERAL KNOWLEDGE QUIZ =====")
    print("Answer the following 3 questions.\\n")

    score = 0

    score += ask_question("1. What is the capital of France?", "Paris")
    score += ask_question("2. Which planet is known as the Red Planet?", "Mars")
    score += ask_question("3. How many days are there in a week?", "7")

    print("===== QUIZ RESULT =====")
    print(f"Your final score: {score}/3")

    if score == 3:
        print("Excellent! You got every question correct.")
    elif score >= 1:
        print("Good effort! Keep learning.")
    else:
        print("Keep practising. You can do better next time!")


if __name__ == "__main__":
    main()
