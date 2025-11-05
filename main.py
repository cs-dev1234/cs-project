#!/usr/bin/python3
"""This is a simple quiz script that tests user
knowledge of programming and math operations.
It consists of multiple randomly generated questions
that user will answer to and receive a score based
on how well they did.
"""
__author__ = "Aleksander Zajac"

from random import randint


def main() -> None:
    name: str = input("Enter your name: ")

    # Concatenating strings to create personalized greeting
    greeting: str = "Hello " + name

    print(
        "\n",
        greeting,
        "\tWelcome to programming quiz.",
        "\tYou will answer 6 questions.\n",
        sep="\n",
    )
    input("Press enter to start...")

    score: int = 0
    user_answer: str = ""

    # Question 1
    base: int = randint(2, 5)
    exponent: int = randint(1, 3)
    print("1. What is result of this operation?", end="\n\t")

    user_answer = input(f"{base} ** {exponent} = ")
    if int(float(user_answer)) == base**exponent:
        score += 1

    # Question 2
    factor: int = randint(2, 5)
    product: int = factor * randint(2, 5)
    print(f"2. If {factor} * x = {product}, what is x?", end="\n\t")

    user_answer = input("x = ")
    if factor * int(float(user_answer)) == product:
        score += 1

    # Question 3
    divisor: int = randint(2, 5)
    quotient: int = randint(2, 5) * divisor
    print(f"3. If x / {divisor} = {quotient}, what is x?", end="\n\t")

    user_answer = input("x = ")
    if int(float(user_answer)) / divisor == quotient:
        score += 1

    # Question 4
    dividend: int = randint(2, 12)
    divisor: int = randint(2, 12)
    print("4. What is the result of this operation?", end="\n\t")

    user_answer = input(f"{dividend} % {divisor} = ")
    if int(float(user_answer)) == dividend % divisor:
        score += 1

    # Question 5
    number_1: int = randint(2, 12)
    number_2: int = randint(2, 12)
    number_3: int = randint(2, 8)
    number_4: int = randint(2, 8)
    print("5. Solve:", end="\n\t")

    prompt: str = f"{number_1} + {number_2} - {number_3} // {number_4} = "
    user_answer = input(prompt)
    if int(float(user_answer)) == number_1 + number_2 - number_3 // number_4:
        score += 1

    # Question 6
    strings: tuple[str] = ("Hello", "Hey", "World", "Foo", "Bar")
    selection: int = randint(0, len(strings) - 1)
    factor: int = randint(2, 4)

    prompt: str = f'"print("{strings[selection]}"*{factor})": '
    print(f"6. What will be the output?", end="\n\t")

    user_answer = input(prompt)
    # Concatenate random string from tuple random amount of times
    if user_answer == strings[selection] * factor:
        score += 1

    # Respond to the user depending on score they got
    responses: tuple[str] = (
        "Better luck next time ;)",
        "You can do better than that",
        "Could've been worse",
        "Halfway there :P",
        "Not bad!",
        "Great job!",
        "You're a natural!",
    )
    print("\nYour score is", score, "/ 6.", responses[score])


if __name__ == "__main__":
    main()
