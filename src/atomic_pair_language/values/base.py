from abc import ABC, abstractmethod


class Value(ABC):
    @abstractmethod
    def sum(self) -> float:
        pass

    @abstractmethod
    def max(self) -> float:
        pass

    @abstractmethod
    def min(self) -> float:
        pass

    @abstractmethod
    def length(self) -> int:
        pass

    @abstractmethod
    def average(self) -> float:
        pass

    @abstractmethod
    def min_dev_average(self, average: float) -> float:
        pass

    @abstractmethod
    def max_dev_average(self, average: float) -> float:
        pass
