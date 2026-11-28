from .base import Value


class Atom(Value):
    def __init__(self, number: float):
        self._number = number

    def __str__(self) -> str:
        return str(self._number)

    def sum(self) -> float:
        return self._number

    def max(self) -> float:
        return self._number

    def min(self) -> float:
        return self._number

    def length(self) -> int:
        return 1

    def average(self) -> float:
        return self._number

    def min_dev_average(self, average: float) -> float:
        return abs(self._number - average)

    def max_dev_average(self, average: float) -> float:
        return abs(self._number - average)
