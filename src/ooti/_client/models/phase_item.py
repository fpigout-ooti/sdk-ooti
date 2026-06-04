from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PhaseItem")


@_attrs_define
class PhaseItem:
    """
    Attributes:
        total_fees (float | None | Unset):
        previous_progress (float | None | Unset):
        current_progress (float | None | Unset):
        past_billed_amount (float | None | Unset):
        production_progress (None | str | Unset):
        planned_amount (None | str | Unset):
        client_fee_pct (float | None | Unset):
        current_total_fees (float | None | Unset):
    """

    total_fees: float | None | Unset = UNSET
    previous_progress: float | None | Unset = UNSET
    current_progress: float | None | Unset = UNSET
    past_billed_amount: float | None | Unset = UNSET
    production_progress: None | str | Unset = UNSET
    planned_amount: None | str | Unset = UNSET
    client_fee_pct: float | None | Unset = UNSET
    current_total_fees: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_fees: float | None | Unset
        if isinstance(self.total_fees, Unset):
            total_fees = UNSET
        else:
            total_fees = self.total_fees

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

        past_billed_amount: float | None | Unset
        if isinstance(self.past_billed_amount, Unset):
            past_billed_amount = UNSET
        else:
            past_billed_amount = self.past_billed_amount

        production_progress: None | str | Unset
        if isinstance(self.production_progress, Unset):
            production_progress = UNSET
        else:
            production_progress = self.production_progress

        planned_amount: None | str | Unset
        if isinstance(self.planned_amount, Unset):
            planned_amount = UNSET
        else:
            planned_amount = self.planned_amount

        client_fee_pct: float | None | Unset
        if isinstance(self.client_fee_pct, Unset):
            client_fee_pct = UNSET
        else:
            client_fee_pct = self.client_fee_pct

        current_total_fees: float | None | Unset
        if isinstance(self.current_total_fees, Unset):
            current_total_fees = UNSET
        else:
            current_total_fees = self.current_total_fees

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees
        if previous_progress is not UNSET:
            field_dict["previous_progress"] = previous_progress
        if current_progress is not UNSET:
            field_dict["current_progress"] = current_progress
        if past_billed_amount is not UNSET:
            field_dict["past_billed_amount"] = past_billed_amount
        if production_progress is not UNSET:
            field_dict["production_progress"] = production_progress
        if planned_amount is not UNSET:
            field_dict["planned_amount"] = planned_amount
        if client_fee_pct is not UNSET:
            field_dict["client_fee_pct"] = client_fee_pct
        if current_total_fees is not UNSET:
            field_dict["current_total_fees"] = current_total_fees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_fees = _parse_total_fees(d.pop("total_fees", UNSET))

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

        def _parse_past_billed_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        past_billed_amount = _parse_past_billed_amount(d.pop("past_billed_amount", UNSET))

        def _parse_production_progress(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        production_progress = _parse_production_progress(d.pop("production_progress", UNSET))

        def _parse_planned_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        planned_amount = _parse_planned_amount(d.pop("planned_amount", UNSET))

        def _parse_client_fee_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        client_fee_pct = _parse_client_fee_pct(d.pop("client_fee_pct", UNSET))

        def _parse_current_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_total_fees = _parse_current_total_fees(d.pop("current_total_fees", UNSET))

        phase_item = cls(
            total_fees=total_fees,
            previous_progress=previous_progress,
            current_progress=current_progress,
            past_billed_amount=past_billed_amount,
            production_progress=production_progress,
            planned_amount=planned_amount,
            client_fee_pct=client_fee_pct,
            current_total_fees=current_total_fees,
        )

        phase_item.additional_properties = d
        return phase_item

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
