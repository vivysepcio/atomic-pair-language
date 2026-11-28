from Value import Value


class Atom(Value):
    def __init__(self, number: float):
        self.__number = number

    def __str__(self) -> str:
        return str(self.__number)

    def sum(self) -> float:
        return self.__number

    def max(self) -> float:
        return self.__number

    def min(self) -> float:
        return self.__number

    def lenght(self) -> int:
        return 1

    def average(self) -> float:
        return self.__number

    def min_dev_average(self, average: float) -> float:
        return abs(self.__number - average)

    def max_dev_average(self, average: float) -> float:
        return abs(self.__number - average)
