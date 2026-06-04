from enum import Enum


class ProjectInputRequestSurfaceUnit(str, Enum):
    FT = "ft"
    M = "m"

    def __str__(self) -> str:
        return str(self.value)
