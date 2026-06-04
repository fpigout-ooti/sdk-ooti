from enum import Enum


class PatchedInvoiceUpdateRequestLanguageType3Type1(str, Enum):
    DE = "de"
    EN = "en"
    ES = "es"
    FR = "fr"
    IT = "it"
    NL = "nl"
    PT = "pt"
    PT_BR = "pt-BR"
    VALUE_8 = ""

    def __str__(self) -> str:
        return str(self.value)
