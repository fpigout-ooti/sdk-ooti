from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.expense_output_category import ExpenseOutputCategory
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExpenseOutput")


@_attrs_define
class ExpenseOutput:
    """
    Attributes:
        id (int | None | Unset):
        accounts (None | str | Unset):
        amount (None | str | Unset):
        api_url (None | str | Unset):
        bill_date (datetime.date | None | Unset):
        category (ExpenseOutputCategory | Unset): * `` - ----
            * `car rental` - Location de voiture
            * `parking` - Parking
            * `travel` - Avion, Train, Bus
            * `taxi` - Taxi
            * `toll` - Péage
            * `housing` - Habitation
            * `phone` - Téléphone
            * `restaurants` - Restaurants
            * `misc` - Divers
            * `mileage` - Frais Kilométrique
        category_display (None | str | Unset):
        comments (None | str | Unset):
        comments_count (None | str | Unset):
        currency (int | None | Unset):
        currency_display (None | str | Unset):
        currency_rate (float | None | Unset):
        date (datetime.date | None | Unset):
        description (None | str | Unset):
        distance (None | str | Unset):
        expense_group (int | None | Unset):
        expense_group_detail (None | str | Unset):
        expense_group_code (None | str | Unset):
        expense_group_api_url (None | str | Unset):
        file (None | str | Unset):
        has_duplicate_receipt (bool | None | Unset):
        invoices (None | str | Unset):
        is_payable (bool | None | Unset):
        is_paid (bool | None | Unset):
        is_billable (bool | None | Unset):
        is_billed (bool | None | Unset):
        local_amount (None | str | Unset):
        orguser (None | str | Unset):
        orguser_display (None | str | Unset):
        phase_display (None | str | Unset):
        project (int | None | Unset):
        project_display (None | str | Unset):
        team_display (None | str | Unset):
        rate_per_km (None | str | Unset):
        requested_on (datetime.date | None | Unset):
        vat (None | str | Unset):
        pk (int | None | Unset):
        orguser_detail (None | str | Unset):
        expense_category (int | None | Unset):
        expense_category_display (None | str | Unset):
        category_detail (None | str | Unset):
        subtotal (None | str | Unset):
        currency_detail (None | str | Unset):
        project_detail (None | str | Unset):
        phase (int | None | Unset):
        team_detail (None | str | Unset):
        tax_codes (list[int | None] | None | Unset):
        tax_codes_detail (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    accounts: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    bill_date: datetime.date | None | Unset = UNSET
    category: ExpenseOutputCategory | Unset = UNSET
    category_display: None | str | Unset = UNSET
    comments: None | str | Unset = UNSET
    comments_count: None | str | Unset = UNSET
    currency: int | None | Unset = UNSET
    currency_display: None | str | Unset = UNSET
    currency_rate: float | None | Unset = UNSET
    date: datetime.date | None | Unset = UNSET
    description: None | str | Unset = UNSET
    distance: None | str | Unset = UNSET
    expense_group: int | None | Unset = UNSET
    expense_group_detail: None | str | Unset = UNSET
    expense_group_code: None | str | Unset = UNSET
    expense_group_api_url: None | str | Unset = UNSET
    file: None | str | Unset = UNSET
    has_duplicate_receipt: bool | None | Unset = UNSET
    invoices: None | str | Unset = UNSET
    is_payable: bool | None | Unset = UNSET
    is_paid: bool | None | Unset = UNSET
    is_billable: bool | None | Unset = UNSET
    is_billed: bool | None | Unset = UNSET
    local_amount: None | str | Unset = UNSET
    orguser: None | str | Unset = UNSET
    orguser_display: None | str | Unset = UNSET
    phase_display: None | str | Unset = UNSET
    project: int | None | Unset = UNSET
    project_display: None | str | Unset = UNSET
    team_display: None | str | Unset = UNSET
    rate_per_km: None | str | Unset = UNSET
    requested_on: datetime.date | None | Unset = UNSET
    vat: None | str | Unset = UNSET
    pk: int | None | Unset = UNSET
    orguser_detail: None | str | Unset = UNSET
    expense_category: int | None | Unset = UNSET
    expense_category_display: None | str | Unset = UNSET
    category_detail: None | str | Unset = UNSET
    subtotal: None | str | Unset = UNSET
    currency_detail: None | str | Unset = UNSET
    project_detail: None | str | Unset = UNSET
    phase: int | None | Unset = UNSET
    team_detail: None | str | Unset = UNSET
    tax_codes: list[int | None] | None | Unset = UNSET
    tax_codes_detail: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        accounts: None | str | Unset
        if isinstance(self.accounts, Unset):
            accounts = UNSET
        else:
            accounts = self.accounts

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        bill_date: None | str | Unset
        if isinstance(self.bill_date, Unset):
            bill_date = UNSET
        elif isinstance(self.bill_date, datetime.date):
            bill_date = self.bill_date.isoformat()
        else:
            bill_date = self.bill_date

        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.value

        category_display: None | str | Unset
        if isinstance(self.category_display, Unset):
            category_display = UNSET
        else:
            category_display = self.category_display

        comments: None | str | Unset
        if isinstance(self.comments, Unset):
            comments = UNSET
        else:
            comments = self.comments

        comments_count: None | str | Unset
        if isinstance(self.comments_count, Unset):
            comments_count = UNSET
        else:
            comments_count = self.comments_count

        currency: int | None | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        currency_display: None | str | Unset
        if isinstance(self.currency_display, Unset):
            currency_display = UNSET
        else:
            currency_display = self.currency_display

        currency_rate: float | None | Unset
        if isinstance(self.currency_rate, Unset):
            currency_rate = UNSET
        else:
            currency_rate = self.currency_rate

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        elif isinstance(self.date, datetime.date):
            date = self.date.isoformat()
        else:
            date = self.date

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        distance: None | str | Unset
        if isinstance(self.distance, Unset):
            distance = UNSET
        else:
            distance = self.distance

        expense_group: int | None | Unset
        if isinstance(self.expense_group, Unset):
            expense_group = UNSET
        else:
            expense_group = self.expense_group

        expense_group_detail: None | str | Unset
        if isinstance(self.expense_group_detail, Unset):
            expense_group_detail = UNSET
        else:
            expense_group_detail = self.expense_group_detail

        expense_group_code: None | str | Unset
        if isinstance(self.expense_group_code, Unset):
            expense_group_code = UNSET
        else:
            expense_group_code = self.expense_group_code

        expense_group_api_url: None | str | Unset
        if isinstance(self.expense_group_api_url, Unset):
            expense_group_api_url = UNSET
        else:
            expense_group_api_url = self.expense_group_api_url

        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        has_duplicate_receipt: bool | None | Unset
        if isinstance(self.has_duplicate_receipt, Unset):
            has_duplicate_receipt = UNSET
        else:
            has_duplicate_receipt = self.has_duplicate_receipt

        invoices: None | str | Unset
        if isinstance(self.invoices, Unset):
            invoices = UNSET
        else:
            invoices = self.invoices

        is_payable: bool | None | Unset
        if isinstance(self.is_payable, Unset):
            is_payable = UNSET
        else:
            is_payable = self.is_payable

        is_paid: bool | None | Unset
        if isinstance(self.is_paid, Unset):
            is_paid = UNSET
        else:
            is_paid = self.is_paid

        is_billable: bool | None | Unset
        if isinstance(self.is_billable, Unset):
            is_billable = UNSET
        else:
            is_billable = self.is_billable

        is_billed: bool | None | Unset
        if isinstance(self.is_billed, Unset):
            is_billed = UNSET
        else:
            is_billed = self.is_billed

        local_amount: None | str | Unset
        if isinstance(self.local_amount, Unset):
            local_amount = UNSET
        else:
            local_amount = self.local_amount

        orguser: None | str | Unset
        if isinstance(self.orguser, Unset):
            orguser = UNSET
        else:
            orguser = self.orguser

        orguser_display: None | str | Unset
        if isinstance(self.orguser_display, Unset):
            orguser_display = UNSET
        else:
            orguser_display = self.orguser_display

        phase_display: None | str | Unset
        if isinstance(self.phase_display, Unset):
            phase_display = UNSET
        else:
            phase_display = self.phase_display

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        project_display: None | str | Unset
        if isinstance(self.project_display, Unset):
            project_display = UNSET
        else:
            project_display = self.project_display

        team_display: None | str | Unset
        if isinstance(self.team_display, Unset):
            team_display = UNSET
        else:
            team_display = self.team_display

        rate_per_km: None | str | Unset
        if isinstance(self.rate_per_km, Unset):
            rate_per_km = UNSET
        else:
            rate_per_km = self.rate_per_km

        requested_on: None | str | Unset
        if isinstance(self.requested_on, Unset):
            requested_on = UNSET
        elif isinstance(self.requested_on, datetime.date):
            requested_on = self.requested_on.isoformat()
        else:
            requested_on = self.requested_on

        vat: None | str | Unset
        if isinstance(self.vat, Unset):
            vat = UNSET
        else:
            vat = self.vat

        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        orguser_detail: None | str | Unset
        if isinstance(self.orguser_detail, Unset):
            orguser_detail = UNSET
        else:
            orguser_detail = self.orguser_detail

        expense_category: int | None | Unset
        if isinstance(self.expense_category, Unset):
            expense_category = UNSET
        else:
            expense_category = self.expense_category

        expense_category_display: None | str | Unset
        if isinstance(self.expense_category_display, Unset):
            expense_category_display = UNSET
        else:
            expense_category_display = self.expense_category_display

        category_detail: None | str | Unset
        if isinstance(self.category_detail, Unset):
            category_detail = UNSET
        else:
            category_detail = self.category_detail

        subtotal: None | str | Unset
        if isinstance(self.subtotal, Unset):
            subtotal = UNSET
        else:
            subtotal = self.subtotal

        currency_detail: None | str | Unset
        if isinstance(self.currency_detail, Unset):
            currency_detail = UNSET
        else:
            currency_detail = self.currency_detail

        project_detail: None | str | Unset
        if isinstance(self.project_detail, Unset):
            project_detail = UNSET
        else:
            project_detail = self.project_detail

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        team_detail: None | str | Unset
        if isinstance(self.team_detail, Unset):
            team_detail = UNSET
        else:
            team_detail = self.team_detail

        tax_codes: list[int | None] | None | Unset
        if isinstance(self.tax_codes, Unset):
            tax_codes = UNSET
        elif isinstance(self.tax_codes, list):
            tax_codes = []
            for tax_codes_type_0_item_data in self.tax_codes:
                tax_codes_type_0_item: int | None
                tax_codes_type_0_item = tax_codes_type_0_item_data
                tax_codes.append(tax_codes_type_0_item)

        else:
            tax_codes = self.tax_codes

        tax_codes_detail: None | str | Unset
        if isinstance(self.tax_codes_detail, Unset):
            tax_codes_detail = UNSET
        else:
            tax_codes_detail = self.tax_codes_detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if amount is not UNSET:
            field_dict["amount"] = amount
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if bill_date is not UNSET:
            field_dict["bill_date"] = bill_date
        if category is not UNSET:
            field_dict["category"] = category
        if category_display is not UNSET:
            field_dict["category_display"] = category_display
        if comments is not UNSET:
            field_dict["comments"] = comments
        if comments_count is not UNSET:
            field_dict["comments_count"] = comments_count
        if currency is not UNSET:
            field_dict["currency"] = currency
        if currency_display is not UNSET:
            field_dict["currency_display"] = currency_display
        if currency_rate is not UNSET:
            field_dict["currency_rate"] = currency_rate
        if date is not UNSET:
            field_dict["date"] = date
        if description is not UNSET:
            field_dict["description"] = description
        if distance is not UNSET:
            field_dict["distance"] = distance
        if expense_group is not UNSET:
            field_dict["expense_group"] = expense_group
        if expense_group_detail is not UNSET:
            field_dict["expense_group_detail"] = expense_group_detail
        if expense_group_code is not UNSET:
            field_dict["expense_group_code"] = expense_group_code
        if expense_group_api_url is not UNSET:
            field_dict["expense_group_api_url"] = expense_group_api_url
        if file is not UNSET:
            field_dict["file"] = file
        if has_duplicate_receipt is not UNSET:
            field_dict["has_duplicate_receipt"] = has_duplicate_receipt
        if invoices is not UNSET:
            field_dict["invoices"] = invoices
        if is_payable is not UNSET:
            field_dict["is_payable"] = is_payable
        if is_paid is not UNSET:
            field_dict["is_paid"] = is_paid
        if is_billable is not UNSET:
            field_dict["is_billable"] = is_billable
        if is_billed is not UNSET:
            field_dict["is_billed"] = is_billed
        if local_amount is not UNSET:
            field_dict["local_amount"] = local_amount
        if orguser is not UNSET:
            field_dict["orguser"] = orguser
        if orguser_display is not UNSET:
            field_dict["orguser_display"] = orguser_display
        if phase_display is not UNSET:
            field_dict["phase_display"] = phase_display
        if project is not UNSET:
            field_dict["project"] = project
        if project_display is not UNSET:
            field_dict["project_display"] = project_display
        if team_display is not UNSET:
            field_dict["team_display"] = team_display
        if rate_per_km is not UNSET:
            field_dict["rate_per_km"] = rate_per_km
        if requested_on is not UNSET:
            field_dict["requested_on"] = requested_on
        if vat is not UNSET:
            field_dict["vat"] = vat
        if pk is not UNSET:
            field_dict["pk"] = pk
        if orguser_detail is not UNSET:
            field_dict["orguser_detail"] = orguser_detail
        if expense_category is not UNSET:
            field_dict["expense_category"] = expense_category
        if expense_category_display is not UNSET:
            field_dict["expense_category_display"] = expense_category_display
        if category_detail is not UNSET:
            field_dict["category_detail"] = category_detail
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if currency_detail is not UNSET:
            field_dict["currency_detail"] = currency_detail
        if project_detail is not UNSET:
            field_dict["project_detail"] = project_detail
        if phase is not UNSET:
            field_dict["phase"] = phase
        if team_detail is not UNSET:
            field_dict["team_detail"] = team_detail
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if tax_codes_detail is not UNSET:
            field_dict["tax_codes_detail"] = tax_codes_detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_accounts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accounts = _parse_accounts(d.pop("accounts", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_bill_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bill_date_type_0 = datetime.date.fromisoformat(data)

                return bill_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        bill_date = _parse_bill_date(d.pop("bill_date", UNSET))

        _category = d.pop("category", UNSET)
        category: ExpenseOutputCategory | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = ExpenseOutputCategory(_category)

        def _parse_category_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_display = _parse_category_display(d.pop("category_display", UNSET))

        def _parse_comments(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments = _parse_comments(d.pop("comments", UNSET))

        def _parse_comments_count(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments_count = _parse_comments_count(d.pop("comments_count", UNSET))

        def _parse_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_currency_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_display = _parse_currency_display(d.pop("currency_display", UNSET))

        def _parse_currency_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        currency_rate = _parse_currency_rate(d.pop("currency_rate", UNSET))

        def _parse_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_type_0 = datetime.date.fromisoformat(data)

                return date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date = _parse_date(d.pop("date", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_distance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        distance = _parse_distance(d.pop("distance", UNSET))

        def _parse_expense_group(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expense_group = _parse_expense_group(d.pop("expense_group", UNSET))

        def _parse_expense_group_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expense_group_detail = _parse_expense_group_detail(d.pop("expense_group_detail", UNSET))

        def _parse_expense_group_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expense_group_code = _parse_expense_group_code(d.pop("expense_group_code", UNSET))

        def _parse_expense_group_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expense_group_api_url = _parse_expense_group_api_url(d.pop("expense_group_api_url", UNSET))

        def _parse_file(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file = _parse_file(d.pop("file", UNSET))

        def _parse_has_duplicate_receipt(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_duplicate_receipt = _parse_has_duplicate_receipt(d.pop("has_duplicate_receipt", UNSET))

        def _parse_invoices(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoices = _parse_invoices(d.pop("invoices", UNSET))

        def _parse_is_payable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_payable = _parse_is_payable(d.pop("is_payable", UNSET))

        def _parse_is_paid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_paid = _parse_is_paid(d.pop("is_paid", UNSET))

        def _parse_is_billable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_billable = _parse_is_billable(d.pop("is_billable", UNSET))

        def _parse_is_billed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_billed = _parse_is_billed(d.pop("is_billed", UNSET))

        def _parse_local_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        local_amount = _parse_local_amount(d.pop("local_amount", UNSET))

        def _parse_orguser(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser = _parse_orguser(d.pop("orguser", UNSET))

        def _parse_orguser_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_display = _parse_orguser_display(d.pop("orguser_display", UNSET))

        def _parse_phase_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phase_display = _parse_phase_display(d.pop("phase_display", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_project_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_display = _parse_project_display(d.pop("project_display", UNSET))

        def _parse_team_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_display = _parse_team_display(d.pop("team_display", UNSET))

        def _parse_rate_per_km(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_per_km = _parse_rate_per_km(d.pop("rate_per_km", UNSET))

        def _parse_requested_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_on_type_0 = datetime.date.fromisoformat(data)

                return requested_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        requested_on = _parse_requested_on(d.pop("requested_on", UNSET))

        def _parse_vat(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vat = _parse_vat(d.pop("vat", UNSET))

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_orguser_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_detail = _parse_orguser_detail(d.pop("orguser_detail", UNSET))

        def _parse_expense_category(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expense_category = _parse_expense_category(d.pop("expense_category", UNSET))

        def _parse_expense_category_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expense_category_display = _parse_expense_category_display(
            d.pop("expense_category_display", UNSET)
        )

        def _parse_category_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_detail = _parse_category_detail(d.pop("category_detail", UNSET))

        def _parse_subtotal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtotal = _parse_subtotal(d.pop("subtotal", UNSET))

        def _parse_currency_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_detail = _parse_currency_detail(d.pop("currency_detail", UNSET))

        def _parse_project_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_detail = _parse_project_detail(d.pop("project_detail", UNSET))

        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_team_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_detail = _parse_team_detail(d.pop("team_detail", UNSET))

        def _parse_tax_codes(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tax_codes_type_0 = []
                _tax_codes_type_0 = data
                for tax_codes_type_0_item_data in _tax_codes_type_0:

                    def _parse_tax_codes_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    tax_codes_type_0_item = _parse_tax_codes_type_0_item(tax_codes_type_0_item_data)

                    tax_codes_type_0.append(tax_codes_type_0_item)

                return tax_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        tax_codes = _parse_tax_codes(d.pop("tax_codes", UNSET))

        def _parse_tax_codes_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_codes_detail = _parse_tax_codes_detail(d.pop("tax_codes_detail", UNSET))

        expense_output = cls(
            id=id,
            accounts=accounts,
            amount=amount,
            api_url=api_url,
            bill_date=bill_date,
            category=category,
            category_display=category_display,
            comments=comments,
            comments_count=comments_count,
            currency=currency,
            currency_display=currency_display,
            currency_rate=currency_rate,
            date=date,
            description=description,
            distance=distance,
            expense_group=expense_group,
            expense_group_detail=expense_group_detail,
            expense_group_code=expense_group_code,
            expense_group_api_url=expense_group_api_url,
            file=file,
            has_duplicate_receipt=has_duplicate_receipt,
            invoices=invoices,
            is_payable=is_payable,
            is_paid=is_paid,
            is_billable=is_billable,
            is_billed=is_billed,
            local_amount=local_amount,
            orguser=orguser,
            orguser_display=orguser_display,
            phase_display=phase_display,
            project=project,
            project_display=project_display,
            team_display=team_display,
            rate_per_km=rate_per_km,
            requested_on=requested_on,
            vat=vat,
            pk=pk,
            orguser_detail=orguser_detail,
            expense_category=expense_category,
            expense_category_display=expense_category_display,
            category_detail=category_detail,
            subtotal=subtotal,
            currency_detail=currency_detail,
            project_detail=project_detail,
            phase=phase,
            team_detail=team_detail,
            tax_codes=tax_codes,
            tax_codes_detail=tax_codes_detail,
        )

        expense_output.additional_properties = d
        return expense_output

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
