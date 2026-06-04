from enum import Enum


class WebhookIntegrationType(str, Enum):
    CUSTOM = "custom"
    MAKE = "make"
    N8N = "n8n"
    ZAPIER = "zapier"

    def __str__(self) -> str:
        return str(self.value)
