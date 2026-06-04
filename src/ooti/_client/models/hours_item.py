from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HoursItem")


@_attrs_define
class HoursItem:
    """
    Attributes:
        invoice (int | None | Unset):
        quantity (float | None | Unset):
        rate (float | None | Unset):
        amount (float | None | Unset):
        item (int | None | Unset):
        project_role (int | None | Unset):
        project_role_display (None | str | Unset):
        phase (int | None | Unset):
        phase_display (None | str | Unset):
        annex (int | None | Unset):
        annex_display (None | str | Unset):
        hours_billed (None | str | Unset):
        hours_previously_billed (float | None | Unset):
        hours_actual (float | None | Unset):
    """

    invoice: int | None | Unset = UNSET
    quantity: float | None | Unset = UNSET
    rate: float | None | Unset = UNSET
    amount: float | None | Unset = UNSET
    item: int | None | Unset = UNSET
    project_role: int | None | Unset = UNSET
    project_role_display: None | str | Unset = UNSET
    phase: int | None | Unset = UNSET
    phase_display: None | str | Unset = UNSET
    annex: int | None | Unset = UNSET
    annex_display: None | str | Unset = UNSET
    hours_billed: None | str | Unset = UNSET
    hours_previously_billed: float | None | Unset = UNSET
    hours_actual: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice: int | None | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        else:
            invoice = self.invoice

        quantity: float | None | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        rate: float | None | Unset
        if isinstance(self.rate, Unset):
            rate = UNSET
        else:
            rate = self.rate

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        item: int | None | Unset
        if isinstance(self.item, Unset):
            item = UNSET
        else:
            item = self.item

        project_role: int | None | Unset
        if isinstance(self.project_role, Unset):
            project_role = UNSET
        else:
            project_role = self.project_role

        project_role_display: None | str | Unset
        if isinstance(self.project_role_display, Unset):
            project_role_display = UNSET
        else:
            project_role_display = self.project_role_display

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        phase_display: None | str | Unset
        if isinstance(self.phase_display, Unset):
            phase_display = UNSET
        else:
            phase_display = self.phase_display

        annex: int | None | Unset
        if isinstance(self.annex, Unset):
            annex = UNSET
        else:
            annex = self.annex

        annex_display: None | str | Unset
        if isinstance(self.annex_display, Unset):
            annex_display = UNSET
        else:
            annex_display = self.annex_display

        hours_billed: None | str | Unset
        if isinstance(self.hours_billed, Unset):
            hours_billed = UNSET
        else:
            hours_billed = self.hours_billed

        hours_previously_billed: float | None | Unset
        if isinstance(self.hours_previously_billed, Unset):
            hours_previously_billed = UNSET
        else:
            hours_previously_billed = self.hours_previously_billed

        hours_actual: float | None | Unset
        if isinstance(self.hours_actual, Unset):
            hours_actual = UNSET
        else:
            hours_actual = self.hours_actual

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if rate is not UNSET:
            field_dict["rate"] = rate
        if amount is not UNSET:
            field_dict["amount"] = amount
        if item is not UNSET:
            field_dict["item"] = item
        if project_role is not UNSET:
            field_dict["project_role"] = project_role
        if project_role_display is not UNSET:
            field_dict["project_role_display"] = project_role_display
        if phase is not UNSET:
            field_dict["phase"] = phase
        if phase_display is not UNSET:
            field_dict["phase_display"] = phase_display
        if annex is not UNSET:
            field_dict["annex"] = annex
        if annex_display is not UNSET:
            field_dict["annex_display"] = annex_display
        if hours_billed is not UNSET:
            field_dict["hours_billed"] = hours_billed
        if hours_previously_billed is not UNSET:
            field_dict["hours_previously_billed"] = hours_previously_billed
        if hours_actual is not UNSET:
            field_dict["hours_actual"] = hours_actual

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

        def _parse_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))

        def _parse_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rate = _parse_rate(d.pop("rate", UNSET))

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_item(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        item = _parse_item(d.pop("item", UNSET))

        def _parse_project_role(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project_role = _parse_project_role(d.pop("project_role", UNSET))

        def _parse_project_role_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_role_display = _parse_project_role_display(d.pop("project_role_display", UNSET))

        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_phase_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phase_display = _parse_phase_display(d.pop("phase_display", UNSET))

        def _parse_annex(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        annex = _parse_annex(d.pop("annex", UNSET))

        def _parse_annex_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        annex_display = _parse_annex_display(d.pop("annex_display", UNSET))

        def _parse_hours_billed(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hours_billed = _parse_hours_billed(d.pop("hours_billed", UNSET))

        def _parse_hours_previously_billed(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hours_previously_billed = _parse_hours_previously_billed(
            d.pop("hours_previously_billed", UNSET)
        )

        def _parse_hours_actual(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hours_actual = _parse_hours_actual(d.pop("hours_actual", UNSET))

        hours_item = cls(
            invoice=invoice,
            quantity=quantity,
            rate=rate,
            amount=amount,
            item=item,
            project_role=project_role,
            project_role_display=project_role_display,
            phase=phase,
            phase_display=phase_display,
            annex=annex,
            annex_display=annex_display,
            hours_billed=hours_billed,
            hours_previously_billed=hours_previously_billed,
            hours_actual=hours_actual,
        )

        hours_item.additional_properties = d
        return hours_item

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
