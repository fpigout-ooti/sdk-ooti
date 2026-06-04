from enum import Enum


class OrganizationOutputProjectProjectedInternalCostsMethod(str, Enum):
    BUDGET = "budget"
    RESOURCE = "resource"

    def __str__(self) -> str:
        return str(self.value)
