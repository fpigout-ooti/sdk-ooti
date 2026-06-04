from enum import Enum


class RevisionSettingsOutputPublicIndexSource(str, Enum):
    ING = "ing"
    MANUAL = "manual"

    def __str__(self) -> str:
        return str(self.value)
