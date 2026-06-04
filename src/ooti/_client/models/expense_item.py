from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExpenseItem")


@_attrs_define
class ExpenseItem:
    """
    Attributes:
        invoice (int | None | Unset):
        item (int | None | Unset):
        expense (int | None | Unset):
        expense_group (int | None | Unset):
        expense_orguser_display (None | str | Unset):
        expense_description (None | str | Unset):
        expense_display (None | str | Unset):
        amount (float | None | Unset):
    """

    invoice: int | None | Unset = UNSET
    item: int | None | Unset = UNSET
    expense: int | None | Unset = UNSET
    expense_group: int | None | Unset = UNSET
    expense_orguser_display: None | str | Unset = UNSET
    expense_description: None | str | Unset = UNSET
    expense_display: None | str | Unset = UNSET
    amount: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice: int | None | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        else:
            invoice = self.invoice

        item: int | None | Unset
        if isinstance(self.item, Unset):
            item = UNSET
        else:
            item = self.item

        expense: int | None | Unset
        if isinstance(self.expense, Unset):
            expense = UNSET
        else:
            expense = self.expense

        expense_group: int | None | Unset
        if isinstance(self.expense_group, Unset):
            expense_group = UNSET
        else:
            expense_group = self.expense_group

        expense_orguser_display: None | str | Unset
        if isinstance(self.expense_orguser_display, Unset):
            expense_orguser_display = UNSET
        else:
            expense_orguser_display = self.expense_orguser_display

        expense_description: None | str | Unset
        if isinstance(self.expense_description, Unset):
            expense_description = UNSET
        else:
            expense_description = self.expense_description

        expense_display: None | str | Unset
        if isinstance(self.expense_display, Unset):
            expense_display = UNSET
        else:
            expense_display = self.expense_display

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if item is not UNSET:
            field_dict["item"] = item
        if expense is not UNSET:
            field_dict["expense"] = expense
        if expense_group is not UNSET:
            field_dict["expense_group"] = expense_group
        if expense_orguser_display is not UNSET:
            field_dict["expense_orguser_display"] = expense_orguser_display
        if expense_description is not UNSET:
            field_dict["expense_description"] = expense_description
        if expense_display is not UNSET:
            field_dict["expense_display"] = expense_display
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_invoice(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice = _parse_invoice(d.pop("invoice", UNSET))

        def _parse_item(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        item = _parse_item(d.pop("item", UNSET))

        def _parse_expense(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expense = _parse_expense(d.pop("expense", UNSET))

        def _parse_expense_group(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expense_group = _parse_expense_group(d.pop("expense_group", UNSET))

        def _parse_expense_orguser_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expense_orguser_display = _parse_expense_orguser_display(
            d.pop("expense_orguser_display", UNSET)
        )

        def _parse_expense_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expense_description = _parse_expense_description(d.pop("expense_description", UNSET))

        def _parse_expense_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expense_display = _parse_expense_display(d.pop("expense_display", UNSET))

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        expense_item = cls(
            invoice=invoice,
            item=item,
            expense=expense,
            expense_group=expense_group,
            expense_orguser_display=expense_orguser_display,
            expense_description=expense_description,
            expense_display=expense_display,
            amount=amount,
        )

        expense_item.additional_properties = d
        return expense_item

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
