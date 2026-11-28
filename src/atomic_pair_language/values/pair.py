from typing import Self

from .base import Value
from .atom import Atom


class Pair(Value):
    def __init__(self, left: Value | None, right: Value | None):
        self.left = left
        self.right = right

    def __str__(self) -> str:
        left = self.left if self.left is not None else "null"
        right = self.right if self.right is not None else "null"

        return f"({str(left)},{str(right)})"

    def length(self) -> int:
        left = self.left.length() if self.left is not None else 0
        right = self.right.length() if self.right is not None else 0

        return left + right

    def calc(self) -> float:
        if not isinstance(self.left, Atom):
            raise TypeError(f"Expected Atom, but found {type(self.left)}\n{self.left}")

        if not isinstance(self.right, Pair):
            raise TypeError(f"Expected Atom, but found {type(self.right)}\n{self.right}")

        atom = self.left
        pair = self.right

        match atom.value:
            case "+":
                return pair.left.calc() + pair.right.calc()
            case "-":
                return pair.left.calc() - pair.right.calc()
            case "*":
                return pair.left.calc() * pair.right.calc()
            case "/":
                return pair.left.calc() / pair.right.calc()
            case _:
                raise ValueError(f"Operation {atom} is not supported")

    def replace_var(self, var_name: str, var_value: str) -> "Pair":
        left = self.left.replace_var(var_name, var_value) if self.left is not None else None
        right = self.right.replace_var(var_name, var_value) if self.right is not None else None

        return Pair(left, right)

    def contains_func_call(self, current_func_scope: dict) -> Self | None:
        if isinstance(self.left, Atom):
            if self.left.value in current_func_scope:
                return self

        left = self.left.contains_func_call(current_func_scope) if self.left is not None else None
        right = (
            self.right.contains_func_call(current_func_scope) if self.right is not None else None
        )

        return left or right

    def replace_func(self, func: "Pair", value: Atom) -> "Pair":
        if self.left is func:
            return Pair(value, self.right)

        if self.right is func:
            return Pair(self.left, value)

        left = self.left.replace_func(func, value) if self.left is not None else None
        right = self.right.replace_func(func, value) if self.right is not None else None

        return Pair(left, right)
