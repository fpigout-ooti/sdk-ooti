from enum import Enum


class PatchedProjectInputRequestStatus(str, Enum):
    ARCHIVED = "archived"
    COMMERCIAL = "commercial"
    COMPLETED = "completed"
    HOLD = "hold"
    LITIGIOUS = "litigious"
    PAID = "paid"
    PROSPECT = "prospect"
    REFUSED = "refused"
    SIGNED = "signed"

    def __str__(self) -> str:
        return str(self.value)
