from enum import Enum


class BaseQuoteRequestStatus(str, Enum):
    APPROVED = "approved"
    DRAFT = "draft"
    REJECTED = "rejected"
    SENT = "sent"
    VALID = "valid"

    def __str__(self) -> str:
        return str(self.value)
