from enum import Enum


class ProjectInputPublicIndexSource(str, Enum):
    ING = "ing"
    MANUAL = "manual"

    def __str__(self) -> str:
        return str(self.value)
