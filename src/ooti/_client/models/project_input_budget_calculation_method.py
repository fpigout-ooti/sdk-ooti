from enum import Enum


class ProjectInputBudgetCalculationMethod(str, Enum):
    COST = "cost"
    MANUAL = "manual"
    SCHEDULING = "scheduling"

    def __str__(self) -> str:
        return str(self.value)
