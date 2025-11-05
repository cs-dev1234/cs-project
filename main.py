#!/usr/bin/python3
"""
This is a quiz program that tests knowledge of programming and math skills.
It consists of multiple randomly generated questions
that user will answer to and receive a score based on how well they did.
"""
__author__ = "Aleksander Zajac"

import random
import operator


QUESTION_COUNT = 6
RETRY_COUNT = 1


###################### QUESTION GENERATION ######################


def generate_equation_question():
    """Generate a question based on math operations."""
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


def generate_comparision_question():
    """Generate a question based on comparsion operations."""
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
    """Generate a question based on boolean expressions."""
    operations = [
        ("and", lambda a, b: a and b),
        ("or", lambda a, b: a or b),
        ("xor", lambda a, b: a ^ b),
    ]

    op_symbol, op_func = random.choice(operations)
    a, b = random.randint(0, 1), random.randint(0, 1)

    question = f"Evaluate boolean expression: {a} {op_symbol} {b} = ?\n1) 0\t2) 1"
    answer = 1.0 if not op_func(a, b) else 2.0
    return question, answer, "boolean"


def generate_loop_question():
    """Generate a question based on python for loops."""
    start, stop, step = random.randint(0, 3), random.randint(5, 15), random.randint(1, 4)
    question = f"How many numbers are printed by: \nfor i in range({start}, {stop}, {step}): \n    print(i)"
    answer = float(len(range(start, stop, step)))
    return question, answer, "loop"


def generate_question():
    """Generate a question of random type"""
    question_type = random.choice(["equation", "comparision", "boolean", "loop"])

    if question_type == "equation":
        return generate_equation_question()
    elif question_type == "comparision":
        return generate_comparision_question()
    elif question_type == "boolean":
        return generate_boolean_question()
    elif question_type == "loop":
        return generate_loop_question()


#################################################################


######################## USER EVALUATION ########################


def get_input(prompt: str):
    """Clean the user input.
    Args:
        prompt (str): Prompt string.
    Returns:
        str: Stripped user input string.
    """
    return input(prompt).strip()


def format_answer(question_type: str, answer: float):
    """For formatting the answer correctly depending on question type.
    Args:
        question_type (str): Type of the question.
        answer (float): Answer to the question.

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
    """Ask a question.
    Args:
        question (str): Question text.
        correct_answer (float): Correct answer to the question.
        retries (int): The amount of retries user has to to input correct answer.
    Returns:
        bool: True if user answer matched the correct answer.
    """
    while retries >= 0:
        user_input = get_input(question + "\n")
        try:
            user_answer = float(user_input)
        except:
            print("Invalid input. Please enter a number (1 or 2 if applicable).\n")
            continue

        if abs(correct_answer - user_answer) < 1e-6:
            return True
        elif retries > 0:
            print(f"Incorrect. You have {retries} {'try' if retries == 1 else 'tries'} left.\n")
        retries -= 1

    return False


def get_score_based_response(score: int, total: int):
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


#################################################################


def main():
    score = 0
    for i in range(QUESTION_COUNT):
        print(f"Question {i + 1}")
        question, answer, q_type = generate_question()
        if ask_question(question=question, correct_answer=answer, retries=RETRY_COUNT):
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was {format_answer(q_type, answer)}\n")

    response = get_score_based_response(score=score, total=QUESTION_COUNT)
    print(f"Your score is {score} / {QUESTION_COUNT}. {response}")


if __name__ == "__main__":
    main()
