from enum import Enum


class JobInvoiceInputRequestIsValidated(str, Enum):
    N = "N"
    VALUE_0 = ""
    Y = "Y"

    def __str__(self) -> str:
        return str(self.value)
