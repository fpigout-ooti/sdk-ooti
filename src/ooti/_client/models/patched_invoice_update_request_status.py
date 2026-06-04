from enum import Enum


class PatchedInvoiceUpdateRequestStatus(str, Enum):
    ARCHIVED = "archived"
    CANCELED = "canceled"
    CLOSED = "closed"
    LATE = "late"
    LITIGIOUS = "litigious"
    NOT_PAID = "not_paid"
    NOT_SENT = "not_sent"
    NOT_VALID = "not_valid"
    NOT_VALID_AUTO = "not_valid_auto"
    PAID = "paid"
    PARTIAL = "partial"
    PARTIALLY_CANCELED = "partially_canceled"
    VALUE_12 = ""

    def __str__(self) -> str:
        return str(self.value)
