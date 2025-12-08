#!/usr/bin/python3
"""
Knowledge Quiz
--------------
This program generates random quiz questions to test knowledge of
basic programming and math concepts. It covers arithmetic operations,
comparisons, boolean logic, and loop behavior. The user answers each
question and receives a score with feedback at the end.
"""
__author__ = "Aleksander Zajac"

import random
import operator


QUESTION_COUNT = 6
RETRY_COUNT = 1

# -------------------- QUESTION GENERATION -------------------- #


def generate_equation_question():
    """
    Generate a math equation using random operands and operators.

    Returns:
        Tuple: A tuple containing following
            - question (str): The formatted question string.
            - answer (float): Correct numerical answer.
            - type (str): The question type identifier ("equation").
    """
    operations = [
        ("+", operator.add),
        ("-", operator.sub),
        ("*", operator.mul),
        ("/", operator.truediv),
        ("%", operator.mod),
        ("//", operator.floordiv),
    ]

    op_symbol, op_func = random.choice(operations)
    a, b = random.randint(1, 10), random.randint(1, 10)

    question = f"{a} {op_symbol} {b} = ?"
    answer = round(float(op_func(a, b)), 2)
    return question, answer, "equation"


def generate_comparison_question():
    """
    Generate a random comparison question using relational operators.

    Returns:
        Tuple: A tuple containing following
            - question (str): The formatted question string.
            - answer (float): 1.0 for True, 2.0 for False.
            - type (str): The question type identifier ("comparison").
    """
    operations = [
        (">", operator.gt),
        ("<", operator.lt),
        ("==", operator.eq),
        ("!=", operator.ne),
        (">=", operator.ge),
        ("<=", operator.le),
    ]

    op_symbol, op_func = random.choice(operations)
    a, b = random.randint(1, 10), random.randint(1, 10)

    question = f"Is {a} {op_symbol} {b}?\n1) True\t2) False"
    answer = 1.0 if op_func(a, b) else 2.0
    return question, answer, "comparision"


def generate_boolean_question():
    """
    Generate a random boolean logic question using AND, OR, XOR.

    Returns:
        Tuple: A tuple containing following
            - question (str): The formatted question string.
            - answer (float): 1.0 for 0 (False), 2.0 for 1 (True).
            - type (str): The question type identifier ("boolean").
    """
    operations = [
        ("and", lambda a, b: a and b),
        ("or", lambda a, b: a or b),
        ("xor", operator.xor),
    ]

    op_symbol, op_func = random.choice(operations)
    a, b = random.randint(0, 1), random.randint(0, 1)

    question = (
        f"Evaluate boolean expression: {a} {op_symbol} {b} = ?\n1) 0\t2) 1"
    )
    answer = 1.0 if op_func(a, b) == 0 else 2.0
    return question, answer, "boolean"


def generate_loop_question():
    """
    Generate a question about Python for loop.

    Returns:
        Tuple: A tuple containing following
            - question (str): The formatted question string.
            - answer (float): Number of iterations.
            - type (str): The question type identifier ("boolean").
    """
    start, stop, step = (
        random.randint(0, 3),
        random.randint(5, 15),
        random.randint(1, 4),
    )
    question = (
        "How many numbers are printed by following expression?"
        + f"\nfor i in range({start}, {stop}, {step}):"
        + "\n    print(i)"
    )
    answer = float(len(range(start, stop, step)))
    return question, answer, "loop"


def generate_question():
    """
    Randomly select and generate question of any type.

    Returns:
        Tuple: A tuple containing following
            - question (str): The formatted question string.
            - answer (float): The correct answer.
            - type (str): The question type identifier.
    """
    question_type = random.choice(
        ["equation", "comparision", "boolean", "loop"]
    )

    if question_type == "equation":
        return generate_equation_question()
    elif question_type == "comparision":
        return generate_comparison_question()
    elif question_type == "boolean":
        return generate_boolean_question()
    elif question_type == "loop":
        return generate_loop_question()


# --------------------------------------------------------------- #


# ----------------------- USER EVALUATION ----------------------- #


def get_input(prompt: str):
    """
    Prompt the user for input and strip whitespace.

    Args:
        prompt (str): Prompt string.

    Returns:
        str: User input with leading and trailing whitespace removed.
    """
    return input(prompt).strip()


def format_answer(question_type: str, answer: float):
    """
    Format the correct answer for display depending on question type.

    Args:
        question_type (str): Type of the question.
        answer (float): Correct answer.

    Returns:
        str: Formated answer string.
    """
    if question_type == "equation" or question_type == "loop":
        return f"{answer:.2f}".rstrip("0").rstrip(".")
    elif question_type == "comparision":
        int_answer = int(answer)
        if int_answer == 1:
            return "True"
        elif int_answer == 2:
            return "False"
    elif question_type == "boolean":
        int_answer = int(answer)
        if int_answer == 1:
            return "0"
        elif int_answer == 2:
            return "1"

    return f"{answer}"


def ask_question(question: str, correct_answer: float, retries: int = 2):
    """
    Ask the user question and validate their response.

    Args:
        question (str): Question text.
        correct_answer (float): Correct answer.
        retries (int): Number of retries allowed.

    Returns:
        bool: True if user answered correctly, False otherwise.
    """
    while retries >= 0:
        user_input = get_input(question + "\n")
        try:
            user_answer = float(user_input)
        except ValueError:
            print(
                "Invalid input. Please enter a number"
                + " (1 or 2 if applicable).\n"
            )
            continue

        if abs(correct_answer - user_answer) < 1e-6:
            return True
        elif retries > 0:
            print(
                f"Incorrect. You have {retries}"
                + f" {'try' if retries == 1 else 'tries'} left.\n"
            )
        retries -= 1

    return False


def get_score_based_response(score: int, total: int):
    """
    Generate feedback message based on the user'score.

    Args:
           score (int): Number of correct answers.
           total (int): Total number of questions.

    Returns:
        str: Feedback message.
    """
    responses = (
        "Better luck next time ;)",
        "You can do better than that",
        "Could've been worse",
        "Halfway there :P",
        "Not bad!",
        "Great job!",
        "You're a natural!",
    )
    index = min(int((score / total) * len(responses)), len(responses) - 1)
    return responses[index]


# --------------------------------------------------------------- #


def main():
    """
    Main function that is an entry point of the program.
    Generates questions, evaluates user answers, and displays final score.
    """
    score = 0
    for i in range(QUESTION_COUNT):
        print(f"Question {i + 1}")
        question, answer, q_type = generate_question()
        if ask_question(
            question=question, correct_answer=answer, retries=RETRY_COUNT
        ):
            print("Correct!\n")
            score += 1
        else:
            print(
                "Wrong! The correct answer was"
                + f" {format_answer(q_type, answer)}\n"
            )

    response = get_score_based_response(score=score, total=QUESTION_COUNT)
    print(f"Your score is {score} / {QUESTION_COUNT}. {response}")


if __name__ == "__main__":
    main()
