from enum import Enum


class PatchedProjectInputRequestLanguage(str, Enum):
    DE = "de"
    EN = "en"
    ES = "es"
    FR = "fr"
    IT = "it"
    NL = "nl"
    PT = "pt"
    PT_BR = "pt-BR"

    def __str__(self) -> str:
        return str(self.value)
