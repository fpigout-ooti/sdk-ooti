from enum import IntEnum


class PatchedInvoiceUpdateRequestType(IntEnum):
    VALUE_12 = 12
    VALUE_5 = 5
    VALUE_1 = 1
    VALUE_4 = 4
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_6 = 6
    VALUE_8 = 8
    VALUE_7 = 7
    VALUE_9 = 9
    VALUE_10 = 10

    def __str__(self) -> str:
        return str(self.value)
