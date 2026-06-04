from enum import Enum


class OrganizationOutputBillingMethod(str, Enum):
    OTHER = "other"
    STRIPE = "stripe"

    def __str__(self) -> str:
        return str(self.value)
