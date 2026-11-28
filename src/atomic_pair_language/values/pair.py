from .base import Value


class Pair(Value):
    def __init__(self, left: Value, right: Value):
        self._left = left
        self._right = right

    def __str__(self) -> str:
        return f"({str(self._left)},{str(self._right)})"

    def sum(self) -> float:
        return self._left.sum() + self._right.sum()

    def max(self) -> float:
        return max(self._left.max(), self._right.max())

    def min(self) -> float:
        return min(self._left.min(), self._right.min())

    def length(self) -> int:
        return self._left.length() + self._right.length()

    def average(self) -> float:
        return self.sum() / self.length()

    def min_dev_average(self, average) -> float:
        return min(self._left.min_dev_average(average), self._right.min_dev_average(average))

    def max_dev_average(self, average) -> float:
        return max(self._left.max_dev_average(average), self._right.max_dev_average(average))
