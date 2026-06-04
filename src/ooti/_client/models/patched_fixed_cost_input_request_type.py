from enum import Enum


class PatchedFixedCostInputRequestType(str, Enum):
    ANNUAL = "annual"
    MONTHLY = "monthly"

    def __str__(self) -> str:
        return str(self.value)
