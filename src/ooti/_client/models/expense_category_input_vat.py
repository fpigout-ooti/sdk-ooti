from enum import Enum


class ExpenseCategoryInputVat(str, Enum):
    DISABLED = "disabled"
    OPTIONAL = "optional"
    REQUIRED = "required"
    VALUE_3 = ""

    def __str__(self) -> str:
        return str(self.value)
