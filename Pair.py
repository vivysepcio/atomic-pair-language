from Value import Value


class Pair(Value):
    def __init__(self, left: Value, right: Value):
        self.__left = left
        self.__right = right

    def __str__(self) -> str:
        return f"({str(self.__left)},{str(self.__right)})"

    def sum(self) -> float:
        return self.__left.sum() + self.__right.sum()

    def max(self) -> float:
        left = self.__left.max()
        right = self.__right.max()

        return left if left > right else right

    def min(self) -> float:
        left = self.__left.min()
        right = self.__left.min()

        return left if left < right else right

    def lenght(self) -> int:
        return self.__left.lenght() + self.__right.lenght()

    def average(self) -> float:
        return self.sum() / self.lenght()

    def min_dev_average(self, average) -> float:
        left = self.__left.min_dev_average(average)
        right = self.__right.min_dev_average(average)

        return left if left <= right else right

    def max_dev_average(self, average) -> float:
        left = self.__left.max_dev_average(average)
        right = self.__right.max_dev_average(average)

        return left if left >= right else right
