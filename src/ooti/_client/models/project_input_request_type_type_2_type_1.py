from enum import Enum


class ProjectInputRequestTypeType2Type1(str, Enum):
    EXTENSION = "extension"
    NEW = "new"
    RENOVATION = "renovation"
    VALUE_3 = ""

    def __str__(self) -> str:
        return str(self.value)
