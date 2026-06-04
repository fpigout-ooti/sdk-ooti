from enum import Enum


class PatchedOrganizationInputRequestProjectOrderingType3Type1(str, Enum):
    CASE_NUMBER = "case_number"
    CASE_NUMBER_INT = "case_number_int"
    PROJECT_TITLE = "project_title"

    def __str__(self) -> str:
        return str(self.value)
