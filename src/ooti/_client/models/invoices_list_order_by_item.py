from enum import Enum


class InvoicesListOrderByItem(str, Enum):
    AMOUNT = "amount"
    BALANCE = "balance"
    CODE = "code"
    DUE_DATE = "due_date"
    INVOICE_DATE = "invoice_date"
    STATUS = "status"
    TYPE = "type"
    VALUE_0 = "-amount"
    VALUE_1 = "-balance"
    VALUE_2 = "-code"
    VALUE_3 = "-due_date"
    VALUE_4 = "-invoice_date"
    VALUE_5 = "-status"
    VALUE_6 = "-type"

    def __str__(self) -> str:
        return str(self.value)
