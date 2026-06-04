from enum import Enum


class PatchedFeeProjectInputRequestCalculationMethod(str, Enum):
    COST_BRACKETS = "cost_brackets"
    FEES = "fees"
    HOURS = "hours"
    MANUAL = "manual"
    SCHEDULING = "scheduling"
    ZONES = "zones"

    def __str__(self) -> str:
        return str(self.value)
