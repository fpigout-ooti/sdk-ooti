from enum import Enum


class PatchedProjectInputRequestDefaultForecastType(str, Enum):
    AT_DELIVERY = "at_delivery"
    CUSTOM = "custom"
    CUSTOM_DYNAMIC = "custom_dynamic"
    FORECAST_RULESET = "forecast_ruleset"
    MIRROR_PRODUCTION = "mirror_production"

    def __str__(self) -> str:
        return str(self.value)
