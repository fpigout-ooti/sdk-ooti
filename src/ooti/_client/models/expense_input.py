from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.expense_input_category import ExpenseInputCategory
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExpenseInput")


@_attrs_define
class ExpenseInput:
    """
    Attributes:
        id (int | None | Unset):
        pk (int | None | Unset):
        orguser (int | None | Unset):
        expense_group (int | None | Unset):
        expense_category (int | None | Unset):
        category (ExpenseInputCategory | Unset): * `` - ----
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
        description (None | str | Unset):
        amount (None | str | Unset):
        subtotal (None | str | Unset):
        vat (None | str | Unset):
        tax_codes (list[int | None] | None | Unset):
        file (None | str | Unset):
        date (datetime.date | None | Unset):
        is_payable (bool | None | Unset):
        is_paid (bool | None | Unset):
        is_billable (bool | None | Unset):
        is_billed (bool | None | Unset):
        bill_date (datetime.date | None | Unset):
        comments (None | str | Unset):
        local_amount (None | str | Unset):
        currency (int | None | Unset):
        currency_rate (float | None | Unset):
        project (int | None | Unset):
        has_duplicate_receipt (bool | None | Unset):
        distance (None | str | Unset):
        rate_per_km (None | str | Unset):
        invoices (None | str | Unset):
        phase (int | None | Unset):
        requested_on (datetime.date | None | Unset):
    """

    id: int | None | Unset = UNSET
    pk: int | None | Unset = UNSET
    orguser: int | None | Unset = UNSET
    expense_group: int | None | Unset = UNSET
    expense_category: int | None | Unset = UNSET
    category: ExpenseInputCategory | Unset = UNSET
    description: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    subtotal: None | str | Unset = UNSET
    vat: None | str | Unset = UNSET
    tax_codes: list[int | None] | None | Unset = UNSET
    file: None | str | Unset = UNSET
    date: datetime.date | None | Unset = UNSET
    is_payable: bool | None | Unset = UNSET
    is_paid: bool | None | Unset = UNSET
    is_billable: bool | None | Unset = UNSET
    is_billed: bool | None | Unset = UNSET
    bill_date: datetime.date | None | Unset = UNSET
    comments: None | str | Unset = UNSET
    local_amount: None | str | Unset = UNSET
    currency: int | None | Unset = UNSET
    currency_rate: float | None | Unset = UNSET
    project: int | None | Unset = UNSET
    has_duplicate_receipt: bool | None | Unset = UNSET
    distance: None | str | Unset = UNSET
    rate_per_km: None | str | Unset = UNSET
    invoices: None | str | Unset = UNSET
    phase: int | None | Unset = UNSET
    requested_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        orguser: int | None | Unset
        if isinstance(self.orguser, Unset):
            orguser = UNSET
        else:
            orguser = self.orguser

        expense_group: int | None | Unset
        if isinstance(self.expense_group, Unset):
            expense_group = UNSET
        else:
            expense_group = self.expense_group

        expense_category: int | None | Unset
        if isinstance(self.expense_category, Unset):
            expense_category = UNSET
        else:
            expense_category = self.expense_category

        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.value

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        subtotal: None | str | Unset
        if isinstance(self.subtotal, Unset):
            subtotal = UNSET
        else:
            subtotal = self.subtotal

        vat: None | str | Unset
        if isinstance(self.vat, Unset):
            vat = UNSET
        else:
            vat = self.vat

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

        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        elif isinstance(self.date, datetime.date):
            date = self.date.isoformat()
        else:
            date = self.date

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

        bill_date: None | str | Unset
        if isinstance(self.bill_date, Unset):
            bill_date = UNSET
        elif isinstance(self.bill_date, datetime.date):
            bill_date = self.bill_date.isoformat()
        else:
            bill_date = self.bill_date

        comments: None | str | Unset
        if isinstance(self.comments, Unset):
            comments = UNSET
        else:
            comments = self.comments

        local_amount: None | str | Unset
        if isinstance(self.local_amount, Unset):
            local_amount = UNSET
        else:
            local_amount = self.local_amount

        currency: int | None | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        currency_rate: float | None | Unset
        if isinstance(self.currency_rate, Unset):
            currency_rate = UNSET
        else:
            currency_rate = self.currency_rate

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        has_duplicate_receipt: bool | None | Unset
        if isinstance(self.has_duplicate_receipt, Unset):
            has_duplicate_receipt = UNSET
        else:
            has_duplicate_receipt = self.has_duplicate_receipt

        distance: None | str | Unset
        if isinstance(self.distance, Unset):
            distance = UNSET
        else:
            distance = self.distance

        rate_per_km: None | str | Unset
        if isinstance(self.rate_per_km, Unset):
            rate_per_km = UNSET
        else:
            rate_per_km = self.rate_per_km

        invoices: None | str | Unset
        if isinstance(self.invoices, Unset):
            invoices = UNSET
        else:
            invoices = self.invoices

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        requested_on: None | str | Unset
        if isinstance(self.requested_on, Unset):
            requested_on = UNSET
        elif isinstance(self.requested_on, datetime.date):
            requested_on = self.requested_on.isoformat()
        else:
            requested_on = self.requested_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if pk is not UNSET:
            field_dict["pk"] = pk
        if orguser is not UNSET:
            field_dict["orguser"] = orguser
        if expense_group is not UNSET:
            field_dict["expense_group"] = expense_group
        if expense_category is not UNSET:
            field_dict["expense_category"] = expense_category
        if category is not UNSET:
            field_dict["category"] = category
        if description is not UNSET:
            field_dict["description"] = description
        if amount is not UNSET:
            field_dict["amount"] = amount
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if vat is not UNSET:
            field_dict["vat"] = vat
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if file is not UNSET:
            field_dict["file"] = file
        if date is not UNSET:
            field_dict["date"] = date
        if is_payable is not UNSET:
            field_dict["is_payable"] = is_payable
        if is_paid is not UNSET:
            field_dict["is_paid"] = is_paid
        if is_billable is not UNSET:
            field_dict["is_billable"] = is_billable
        if is_billed is not UNSET:
            field_dict["is_billed"] = is_billed
        if bill_date is not UNSET:
            field_dict["bill_date"] = bill_date
        if comments is not UNSET:
            field_dict["comments"] = comments
        if local_amount is not UNSET:
            field_dict["local_amount"] = local_amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if currency_rate is not UNSET:
            field_dict["currency_rate"] = currency_rate
        if project is not UNSET:
            field_dict["project"] = project
        if has_duplicate_receipt is not UNSET:
            field_dict["has_duplicate_receipt"] = has_duplicate_receipt
        if distance is not UNSET:
            field_dict["distance"] = distance
        if rate_per_km is not UNSET:
            field_dict["rate_per_km"] = rate_per_km
        if invoices is not UNSET:
            field_dict["invoices"] = invoices
        if phase is not UNSET:
            field_dict["phase"] = phase
        if requested_on is not UNSET:
            field_dict["requested_on"] = requested_on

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

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_orguser(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        orguser = _parse_orguser(d.pop("orguser", UNSET))

        def _parse_expense_group(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expense_group = _parse_expense_group(d.pop("expense_group", UNSET))

        def _parse_expense_category(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expense_category = _parse_expense_category(d.pop("expense_category", UNSET))

        _category = d.pop("category", UNSET)
        category: ExpenseInputCategory | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = ExpenseInputCategory(_category)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_subtotal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtotal = _parse_subtotal(d.pop("subtotal", UNSET))

        def _parse_vat(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vat = _parse_vat(d.pop("vat", UNSET))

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

        def _parse_file(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file = _parse_file(d.pop("file", UNSET))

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

        def _parse_comments(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments = _parse_comments(d.pop("comments", UNSET))

        def _parse_local_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        local_amount = _parse_local_amount(d.pop("local_amount", UNSET))

        def _parse_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_currency_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        currency_rate = _parse_currency_rate(d.pop("currency_rate", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_has_duplicate_receipt(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_duplicate_receipt = _parse_has_duplicate_receipt(d.pop("has_duplicate_receipt", UNSET))

        def _parse_distance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        distance = _parse_distance(d.pop("distance", UNSET))

        def _parse_rate_per_km(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_per_km = _parse_rate_per_km(d.pop("rate_per_km", UNSET))

        def _parse_invoices(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoices = _parse_invoices(d.pop("invoices", UNSET))

        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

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

        expense_input = cls(
            id=id,
            pk=pk,
            orguser=orguser,
            expense_group=expense_group,
            expense_category=expense_category,
            category=category,
            description=description,
            amount=amount,
            subtotal=subtotal,
            vat=vat,
            tax_codes=tax_codes,
            file=file,
            date=date,
            is_payable=is_payable,
            is_paid=is_paid,
            is_billable=is_billable,
            is_billed=is_billed,
            bill_date=bill_date,
            comments=comments,
            local_amount=local_amount,
            currency=currency,
            currency_rate=currency_rate,
            project=project,
            has_duplicate_receipt=has_duplicate_receipt,
            distance=distance,
            rate_per_km=rate_per_km,
            invoices=invoices,
            phase=phase,
            requested_on=requested_on,
        )

        expense_input.additional_properties = d
        return expense_input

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
