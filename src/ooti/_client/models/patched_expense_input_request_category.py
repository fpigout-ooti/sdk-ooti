from enum import Enum


class PatchedExpenseInputRequestCategory(str, Enum):
    CAR_RENTAL = "car rental"
    HOUSING = "housing"
    MILEAGE = "mileage"
    MISC = "misc"
    PARKING = "parking"
    PHONE = "phone"
    RESTAURANTS = "restaurants"
    TAXI = "taxi"
    TOLL = "toll"
    TRAVEL = "travel"
    VALUE_0 = ""

    def __str__(self) -> str:
        return str(self.value)
