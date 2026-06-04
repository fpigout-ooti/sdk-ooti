from enum import Enum


class PatchedOrganizationInputRequestFixedCostMethod(str, Enum):
    PAYROLL = "payroll"
    TIME = "time"

    def __str__(self) -> str:
        return str(self.value)
