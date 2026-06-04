from enum import Enum


class PatchedOrganizationInputRequestInvoiceSeparator(str, Enum):
    NO_SEPARATOR = "no_separator"
    VALUE_0 = "-"
    VALUE_1 = "/"

    def __str__(self) -> str:
        return str(self.value)
