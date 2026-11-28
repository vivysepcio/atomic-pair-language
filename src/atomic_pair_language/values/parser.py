from .atom import Atom
from .base import Value
from .pair import Pair


def parse_value(source: str) -> Value:
    string = source.strip()

    if not string:
        raise ValueError("Empty value")

    if string[0] == "(" and string[-1] == ")":
        count = 0
        is_unnecessary = True

        for i, char in enumerate(string):
            if char == "(":
                count += 1
            elif char == ")":
                count -= 1

            if count < 0:
                raise ValueError("Invalid parentheses")

            if count == 0 and i < len(string) - 1:
                is_unnecessary = False
                break

        if count != 0:
            raise ValueError("Invalid parentheses")

        if is_unnecessary:
            return Value(string[1:-1])

    count = 0

    for i, char in enumerate(string):
        if char == "(":
            count += 1
        elif char == ")":
            count -= 1
        elif char == "," and count == 0:
            left = string[:i].strip()
            right = string[i + 1 :].strip()

            if not left or not right:
                raise ValueError("Invalid pair")

            return Pair(Value(left), Value(right))

    try:
        return Atom(float(string))
    except ValueError as exc:
        raise ValueError(f"Invalid atomic value: {string}") from exc
