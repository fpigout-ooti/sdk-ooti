from enum import Enum


class PatchedRevisionSettingsInputRequestRevisionMethod(str, Enum):
    DEDUCT_SUBCONTRACTS = "deduct_subcontracts"
    TOTAL = "total"
    TOTAL_WITHOUT_SUB = "total_without_sub"

    def __str__(self) -> str:
        return str(self.value)
