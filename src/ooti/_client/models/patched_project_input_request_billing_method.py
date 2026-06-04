from enum import Enum


class PatchedProjectInputRequestBillingMethod(str, Enum):
    CURRENT_PROGRESS = "current_progress"
    MANUAL_PLANNED = "manual_planned"
    PLANNED_AMOUNT = "planned_amount"

    def __str__(self) -> str:
        return str(self.value)
