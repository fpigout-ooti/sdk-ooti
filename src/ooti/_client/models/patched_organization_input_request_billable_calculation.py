from enum import Enum


class PatchedOrganizationInputRequestBillableCalculation(str, Enum):
    PLANNED = "planned"
    PROGRESS = "progress"

    def __str__(self) -> str:
        return str(self.value)
