from abc import ABC, abstractmethod


class Value(ABC):
    @abstractmethod
    def sum(self) -> float: pass

    @abstractmethod
    def max(self) -> float: pass

    @abstractmethod
    def min(self) -> float: pass

    @abstractmethod
    def lenght(self) -> int: pass

    @abstractmethod
    def average(self) -> float: pass

    @abstractmethod
    def min_dev_average(self, average: float) -> float: pass

    @abstractmethod
    def max_dev_average(self, average: float) -> float: pass

    @staticmethod
    def parse(string: str) -> 'Value':
        from Atom import Atom
        from Pair import Pair

        if string[0] == '(' and string[-1] == ')':
            count = 0
            is_unnecessary = True

            for i in range(len(string)):
                if string[i] == '(':
                    count += 1

                elif string[i] == ')':
                    count -= 1

                if count == 0 and i < len(string) - 1:
                    is_unnecessary = False
                    break

            if is_unnecessary:
                return Value.parse(string[1:-1])

        if string.find(',') == -1:
            return Atom(float(string))

        count = 0

        for i in range(len(string)):
            if string[i] == '(':
                count += 1

            elif string[i] == ')':
                count -= 1

            elif string[i] == ',' and count == 0:
                left = string[:i].strip()
                right = string[i+1:].strip()

                return Pair(Value.parse(left), Value.parse(right))
