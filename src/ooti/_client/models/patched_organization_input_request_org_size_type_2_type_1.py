from enum import Enum


class PatchedOrganizationInputRequestOrgSizeType2Type1(str, Enum):
    VALUE_0 = "1"
    VALUE_1 = "2-3"
    VALUE_2 = "4-15"
    VALUE_3 = "16-25"
    VALUE_4 = "26-50"
    VALUE_5 = "51+"
    VALUE_6 = ""

    def __str__(self) -> str:
        return str(self.value)
