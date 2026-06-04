from enum import Enum


class PatchedOrgUserInputRequestEmpTypeType2Type1(str, Enum):
    CONSULTANT = "consultant"
    EMPLOYEE = "employee"
    FREELANCER = "freelancer"
    INTERN = "intern"
    STUDENT = "student"
    VALUE_5 = ""

    def __str__(self) -> str:
        return str(self.value)
