from enum import Enum


class PatchedInvoiceUpdateRequestInvoiceTemplate(str, Enum):
    BILLABLE_CUMULATIVE = "billable_cumulative"
    CO_CONTRACTORS = "co_contractors"
    CUMULATIVE = "cumulative"
    CUMULATIVE_DETAIL = "cumulative_detail"
    INCREMENTAL = "incremental"
    INCREMENTAL_DETAIL = "incremental_detail"
    NO_PROGRESS = "no_progress"
    ONLY_AMOUNT = "only_amount"
    ONLY_BILLABLE = "only_billable"

    def __str__(self) -> str:
        return str(self.value)
