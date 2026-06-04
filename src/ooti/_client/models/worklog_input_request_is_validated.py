from enum import Enum


class WorklogInputRequestIsValidated(str, Enum):
    N = "N"
    VALUE_0 = ""
    Y = "Y"

    def __str__(self) -> str:
        return str(self.value)
