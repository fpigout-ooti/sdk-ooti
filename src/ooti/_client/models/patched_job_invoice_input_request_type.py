from enum import Enum


class PatchedJobInvoiceInputRequestType(str, Enum):
    CO = "co"
    DIRECT_SUB = "direct-sub"
    SUB = "sub"

    def __str__(self) -> str:
        return str(self.value)
