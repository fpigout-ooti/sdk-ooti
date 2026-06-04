from enum import Enum


class OrganizationInputBillableCalculation(str, Enum):
    PLANNED = "planned"
    PROGRESS = "progress"

    def __str__(self) -> str:
        return str(self.value)
