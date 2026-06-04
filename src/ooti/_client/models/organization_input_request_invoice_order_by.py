from enum import Enum


class OrganizationInputRequestInvoiceOrderBy(str, Enum):
    CODE = "code"
    INVOICE_DATE = "invoice_date"
    NUMBER = "number"
    YEAR_MONTH_CODE = "year_month_code"

    def __str__(self) -> str:
        return str(self.value)
