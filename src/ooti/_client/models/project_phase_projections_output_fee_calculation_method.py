from enum import Enum


class ProjectPhaseProjectionsOutputFeeCalculationMethod(str, Enum):
    AMOUNT = "amount"
    COSTS_PCT = "costs_pct"
    FEES_PCT = "fees_pct"
    SUBPHASES = "subphases"

    def __str__(self) -> str:
        return str(self.value)
