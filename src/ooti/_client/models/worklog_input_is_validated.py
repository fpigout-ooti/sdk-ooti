from enum import Enum


class WorklogInputIsValidated(str, Enum):
    N = "N"
    VALUE_0 = ""
    Y = "Y"

    def __str__(self) -> str:
        return str(self.value)
