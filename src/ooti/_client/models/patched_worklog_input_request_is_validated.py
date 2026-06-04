from enum import Enum


class PatchedWorklogInputRequestIsValidated(str, Enum):
    N = "N"
    VALUE_0 = ""
    Y = "Y"

    def __str__(self) -> str:
        return str(self.value)
