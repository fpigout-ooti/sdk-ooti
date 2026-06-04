from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InsourceItem")


@_attrs_define
class InsourceItem:
    """
    Attributes:
        project (int | None | Unset):
        project_display (None | str | Unset):
        budgeted_hours_total (float | None | Unset):
        previous_progress (float | None | Unset):
        current_progress (float | None | Unset):
        amount (float | None | Unset):
        quantity (float | None | Unset):
        rate (float | None | Unset):
    """

    project: int | None | Unset = UNSET
    project_display: None | str | Unset = UNSET
    budgeted_hours_total: float | None | Unset = UNSET
    previous_progress: float | None | Unset = UNSET
    current_progress: float | None | Unset = UNSET
    amount: float | None | Unset = UNSET
    quantity: float | None | Unset = UNSET
    rate: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        budgeted_hours_total: float | None | Unset
        if isinstance(self.budgeted_hours_total, Unset):
            budgeted_hours_total = UNSET
        else:
            budgeted_hours_total = self.budgeted_hours_total

        previous_progress: float | None | Unset
        if isinstance(self.previous_progress, Unset):
            previous_progress = UNSET
        else:
            previous_progress = self.previous_progress

        current_progress: float | None | Unset
        if isinstance(self.current_progress, Unset):
            current_progress = UNSET
        else:
            current_progress = self.current_progress

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if project is not UNSET:
            field_dict["project"] = project
        if project_display is not UNSET:
            field_dict["project_display"] = project_display
        if budgeted_hours_total is not UNSET:
            field_dict["budgeted_hours_total"] = budgeted_hours_total
        if previous_progress is not UNSET:
            field_dict["previous_progress"] = previous_progress
        if current_progress is not UNSET:
            field_dict["current_progress"] = current_progress
        if amount is not UNSET:
            field_dict["amount"] = amount
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if rate is not UNSET:
            field_dict["rate"] = rate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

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

        def _parse_budgeted_hours_total(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        budgeted_hours_total = _parse_budgeted_hours_total(d.pop("budgeted_hours_total", UNSET))

        def _parse_previous_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        previous_progress = _parse_previous_progress(d.pop("previous_progress", UNSET))

        def _parse_current_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_progress = _parse_current_progress(d.pop("current_progress", UNSET))

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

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

        insource_item = cls(
            project=project,
            project_display=project_display,
            budgeted_hours_total=budgeted_hours_total,
            previous_progress=previous_progress,
            current_progress=current_progress,
            amount=amount,
            quantity=quantity,
            rate=rate,
        )

        insource_item.additional_properties = d
        return insource_item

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
