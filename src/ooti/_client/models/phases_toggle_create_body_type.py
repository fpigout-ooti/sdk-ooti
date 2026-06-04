from enum import Enum


class PhasesToggleCreateBodyType(str, Enum):
    AREA = "area"
    PLAN = "plan"
    PROJECT = "project"
    ZONE = "zone"

    def __str__(self) -> str:
        return str(self.value)
