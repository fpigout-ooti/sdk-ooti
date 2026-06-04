from enum import Enum


class PatchedOrganizationInputRequestOrgTypesType0Item(str, Enum):
    ARCHITECTURE = "architecture"
    ENGINEERING = "engineering"
    INTERIOR_ARCHITECTURE = "interior architecture"
    LANDSCAPE_ARCHITECTURE = "landscape architecture"
    OTHER = "other"
    TECHNICAL_DESIGN = "technical design"
    URBAN_ARCHITECTURE = "urban architecture"

    def __str__(self) -> str:
        return str(self.value)
