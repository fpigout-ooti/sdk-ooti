from enum import Enum


class OrganizationOutputInvoiceSeparator(str, Enum):
    NO_SEPARATOR = "no_separator"
    VALUE_0 = "-"
    VALUE_1 = "/"

    def __str__(self) -> str:
        return str(self.value)
