from enum import Enum


class PatchedProjectPhaseInputRequestProgressCalculationMethod(str, Enum):
    BUDGET = "budget"
    DELIVERABLES = "deliverables"
    REVISIONS = "revisions"
    SIMPLE_AVERAGE = "simple_average"
    WEIGHTED_AVERAGE = "weighted_average"

    def __str__(self) -> str:
        return str(self.value)
