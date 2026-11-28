from abc import ABC, abstractmethod


class Value(ABC):
    @abstractmethod
    def calc(self) -> float:
        pass

    @abstractmethod
    def length(self) -> int:
        pass

    @abstractmethod
    def replace_var(self, var_name: str, var_value: str) -> "Value":
        pass

    @abstractmethod
    def contains_func_call(self, current_func_scope: dict) -> "Value | None":
        pass

    @abstractmethod
    def replace_func(self, func, value) -> "Value":
        pass
