from enum import Enum


class PatchedInvoiceUpdateRequestPaymentTypeType3Type1(str, Enum):
    A = "A"
    C = "C"
    E = "E"
    L = "L"
    P = "P"
    S = "S"
    U = "U"
    V = "V"
    VALUE_8 = ""

    def __str__(self) -> str:
        return str(self.value)
