from enum import Enum


class PatchedProjectInputRequestProjectType(str, Enum):
    COMMERCIAL = "commercial"
    CULTURAL = "cultural"
    EDUCATIONAL = "educational"
    HEALTHCARE = "healthcare"
    HOSPITALITY = "hospitality"
    INDUSTRIAL = "industrial"
    PUBLIC = "public"
    REFURBISHMENT = "refurbishment"
    RELIGIOUS = "religious"
    RESIDENTIAL = "residential"
    SPORT = "sport"
    URBANISM = "urbanism"

    def __str__(self) -> str:
        return str(self.value)
