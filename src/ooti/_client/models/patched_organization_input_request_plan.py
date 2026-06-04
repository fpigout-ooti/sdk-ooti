from enum import Enum


class PatchedOrganizationInputRequestPlan(str, Enum):
    AGENCY_USER = "agency_user"
    CUSTOM = "custom"
    ENTERPRISE_USER = "enterprise_user"
    PREMIUM = "premium"
    PRO = "pro"
    STARTER = "starter"
    STUDIO_USER = "studio_user"

    def __str__(self) -> str:
        return str(self.value)
