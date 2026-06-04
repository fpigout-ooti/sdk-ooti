from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChecklistInvoice")


@_attrs_define
class ChecklistInvoice:
    """
    Attributes:
        date (bool | None | Unset):
        due_date (bool | None | Unset):
        number (bool | None | Unset):
        unit_prices (bool | None | Unset):
        purchase_order (bool | None | Unset):
        amount (bool | None | Unset):
        items (bool | None | Unset):
        items_billable (bool | None | Unset):
        deduction_for_anticipated_payment (bool | None | Unset):
        charge_for_late_payment (bool | None | Unset):
    """

    date: bool | None | Unset = UNSET
    due_date: bool | None | Unset = UNSET
    number: bool | None | Unset = UNSET
    unit_prices: bool | None | Unset = UNSET
    purchase_order: bool | None | Unset = UNSET
    amount: bool | None | Unset = UNSET
    items: bool | None | Unset = UNSET
    items_billable: bool | None | Unset = UNSET
    deduction_for_anticipated_payment: bool | None | Unset = UNSET
    charge_for_late_payment: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date: bool | None | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        else:
            date = self.date

        due_date: bool | None | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        else:
            due_date = self.due_date

        number: bool | None | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        unit_prices: bool | None | Unset
        if isinstance(self.unit_prices, Unset):
            unit_prices = UNSET
        else:
            unit_prices = self.unit_prices

        purchase_order: bool | None | Unset
        if isinstance(self.purchase_order, Unset):
            purchase_order = UNSET
        else:
            purchase_order = self.purchase_order

        amount: bool | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        items: bool | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        else:
            items = self.items

        items_billable: bool | None | Unset
        if isinstance(self.items_billable, Unset):
            items_billable = UNSET
        else:
            items_billable = self.items_billable

        deduction_for_anticipated_payment: bool | None | Unset
        if isinstance(self.deduction_for_anticipated_payment, Unset):
            deduction_for_anticipated_payment = UNSET
        else:
            deduction_for_anticipated_payment = self.deduction_for_anticipated_payment

        charge_for_late_payment: bool | None | Unset
        if isinstance(self.charge_for_late_payment, Unset):
            charge_for_late_payment = UNSET
        else:
            charge_for_late_payment = self.charge_for_late_payment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if date is not UNSET:
            field_dict["date"] = date
        if due_date is not UNSET:
            field_dict["due_date"] = due_date
        if number is not UNSET:
            field_dict["number"] = number
        if unit_prices is not UNSET:
            field_dict["unit_prices"] = unit_prices
        if purchase_order is not UNSET:
            field_dict["purchase_order"] = purchase_order
        if amount is not UNSET:
            field_dict["amount"] = amount
        if items is not UNSET:
            field_dict["items"] = items
        if items_billable is not UNSET:
            field_dict["items_billable"] = items_billable
        if deduction_for_anticipated_payment is not UNSET:
            field_dict["deduction_for_anticipated_payment"] = deduction_for_anticipated_payment
        if charge_for_late_payment is not UNSET:
            field_dict["charge_for_late_payment"] = charge_for_late_payment

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_date(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        date = _parse_date(d.pop("date", UNSET))

        def _parse_due_date(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        due_date = _parse_due_date(d.pop("due_date", UNSET))

        def _parse_number(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_unit_prices(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        unit_prices = _parse_unit_prices(d.pop("unit_prices", UNSET))

        def _parse_purchase_order(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        purchase_order = _parse_purchase_order(d.pop("purchase_order", UNSET))

        def _parse_amount(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_items(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))

        def _parse_items_billable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        items_billable = _parse_items_billable(d.pop("items_billable", UNSET))

        def _parse_deduction_for_anticipated_payment(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deduction_for_anticipated_payment = _parse_deduction_for_anticipated_payment(
            d.pop("deduction_for_anticipated_payment", UNSET)
        )

        def _parse_charge_for_late_payment(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        charge_for_late_payment = _parse_charge_for_late_payment(
            d.pop("charge_for_late_payment", UNSET)
        )

        checklist_invoice = cls(
            date=date,
            due_date=due_date,
            number=number,
            unit_prices=unit_prices,
            purchase_order=purchase_order,
            amount=amount,
            items=items,
            items_billable=items_billable,
            deduction_for_anticipated_payment=deduction_for_anticipated_payment,
            charge_for_late_payment=charge_for_late_payment,
        )

        checklist_invoice.additional_properties = d
        return checklist_invoice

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
