from enum import Enum


class OrganizationOutputFixedCostMethod(str, Enum):
    PAYROLL = "payroll"
    TIME = "time"

    def __str__(self) -> str:
        return str(self.value)
