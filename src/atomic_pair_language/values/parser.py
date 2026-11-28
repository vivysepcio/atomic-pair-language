import re

from .atom import Atom
from .base import Value
from .pair import Pair

def parse_value(string: str) -> Value | None:
    if string[0] == "(" and string[-1] == ")":
        count = 0
        is_unnecessary = True

        for i in range(len(string)):
            if string[i] == "(":
                count += 1

            elif string[i] == ")":
                count -= 1

            if count == 0 and i < len(string) - 1:
                is_unnecessary = False
                break

        if is_unnecessary:
            return parse_value(string[1:-1])

    if string.find(",") == -1:
        if string == "null":
            return None

        # Black magic of regex :D
        # Checking that the string has the form of an algebraic expression with operations +, -, *, /.
        # Can contain numbers (including float) and Latin letters (variables).
        # Read more in README.md
        formula_pattern = re.compile(
            r"^(?=.*[+\-*/])(?=.*[a-zA-Z0-9()])[a-zA-Z0-9._+\-*/()\s]+$"
        )

        if re.fullmatch(formula_pattern, string):
            return parse_formula(string)

        return Atom(string)

    count = 0

    for i in range(len(string)):
        if string[i] == "(":
            count += 1

        elif string[i] == ")":
            count -= 1

        elif string[i] == "," and count == 0:
            left = string[:i].strip()
            right = string[i + 1:].strip()

            return Pair(parse_value(left), parse_value(right))

    return None


def parse_formula(string: str) -> Value:
    ops = ["+", "-", "*", "/"]
    op_id = -1
    current_op = 0

    while op_id == -1 and current_op < len(ops):
        for i in range(len(string)):
            if string[i] == ops[current_op]:
                op_id = i

        current_op += 1

    if op_id == -1:
        return Atom(string.strip())

    return Pair(
        Atom((string[op_id]).strip()),
        Pair(
            parse_formula((string[:op_id]).strip()),
            parse_formula((string[op_id + 1:]).strip()),
        ),
    )
