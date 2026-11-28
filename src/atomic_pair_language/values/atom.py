from .base import Value


class Atom(Value):
    def __init__(self, value: str):
        self.value = value

    def number(self) -> float:
        return float(self.value)

    def __str__(self) -> str:
        return self.value

    def length(self) -> int:
        return 1

    def calc(self) -> float:
        return self.number()

    def replace_var(self, var_name: str, var_value: str) -> "Atom":
        if self.value == var_name:
            return Atom(var_value)

        return Atom(self.value)

    def contains_func_call(self, current_func_scope: dict) -> None:
        return None

    def replace_func(self, func, value) -> "Atom":
        return Atom(self.value)
