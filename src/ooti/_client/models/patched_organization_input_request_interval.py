from enum import Enum


class PatchedOrganizationInputRequestInterval(str, Enum):
    ANNUAL = "annual"
    MONTHLY = "monthly"

    def __str__(self) -> str:
        return str(self.value)
