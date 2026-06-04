from enum import Enum


class OrganizationInputRequestFixedCostMethod(str, Enum):
    PAYROLL = "payroll"
    TIME = "time"

    def __str__(self) -> str:
        return str(self.value)
