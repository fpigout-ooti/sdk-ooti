from enum import Enum


class OrganizationInputRequestProjectProjectedInternalCostsMethod(str, Enum):
    BUDGET = "budget"
    RESOURCE = "resource"

    def __str__(self) -> str:
        return str(self.value)
