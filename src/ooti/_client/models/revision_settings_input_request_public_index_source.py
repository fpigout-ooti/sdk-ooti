from enum import Enum


class RevisionSettingsInputRequestPublicIndexSource(str, Enum):
    ING = "ing"
    MANUAL = "manual"

    def __str__(self) -> str:
        return str(self.value)
