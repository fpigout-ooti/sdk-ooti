from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnnexItem")


@_attrs_define
class AnnexItem:
    """
    Attributes:
        invoice (int | None | Unset):
        item (int | None | Unset):
        annex (int | None | Unset):
        annex_display (None | str | Unset):
        is_ffne (bool | None | Unset):
        previous_progress (float | None | Unset):
        current_progress (float | None | Unset):
        amount (float | None | Unset):
        is_billable (bool | None | Unset):
        past_billed_amount (float | None | Unset):
        production_progress (None | str | Unset):
        planned_amount (None | str | Unset):
        client_fee_pct (float | None | Unset):
        total_fees (float | None | Unset):
        current_total_fees (float | None | Unset):
    """

    invoice: int | None | Unset = UNSET
    item: int | None | Unset = UNSET
    annex: int | None | Unset = UNSET
    annex_display: None | str | Unset = UNSET
    is_ffne: bool | None | Unset = UNSET
    previous_progress: float | None | Unset = UNSET
    current_progress: float | None | Unset = UNSET
    amount: float | None | Unset = UNSET
    is_billable: bool | None | Unset = UNSET
    past_billed_amount: float | None | Unset = UNSET
    production_progress: None | str | Unset = UNSET
    planned_amount: None | str | Unset = UNSET
    client_fee_pct: float | None | Unset = UNSET
    total_fees: float | None | Unset = UNSET
    current_total_fees: float | None | Unset = UNSET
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

        is_ffne: bool | None | Unset
        if isinstance(self.is_ffne, Unset):
            is_ffne = UNSET
        else:
            is_ffne = self.is_ffne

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

        is_billable: bool | None | Unset
        if isinstance(self.is_billable, Unset):
            is_billable = UNSET
        else:
            is_billable = self.is_billable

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

        total_fees: float | None | Unset
        if isinstance(self.total_fees, Unset):
            total_fees = UNSET
        else:
            total_fees = self.total_fees

        current_total_fees: float | None | Unset
        if isinstance(self.current_total_fees, Unset):
            current_total_fees = UNSET
        else:
            current_total_fees = self.current_total_fees

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if item is not UNSET:
            field_dict["item"] = item
        if annex is not UNSET:
            field_dict["annex"] = annex
        if annex_display is not UNSET:
            field_dict["annex_display"] = annex_display
        if is_ffne is not UNSET:
            field_dict["is_ffne"] = is_ffne
        if previous_progress is not UNSET:
            field_dict["previous_progress"] = previous_progress
        if current_progress is not UNSET:
            field_dict["current_progress"] = current_progress
        if amount is not UNSET:
            field_dict["amount"] = amount
        if is_billable is not UNSET:
            field_dict["is_billable"] = is_billable
        if past_billed_amount is not UNSET:
            field_dict["past_billed_amount"] = past_billed_amount
        if production_progress is not UNSET:
            field_dict["production_progress"] = production_progress
        if planned_amount is not UNSET:
            field_dict["planned_amount"] = planned_amount
        if client_fee_pct is not UNSET:
            field_dict["client_fee_pct"] = client_fee_pct
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees
        if current_total_fees is not UNSET:
            field_dict["current_total_fees"] = current_total_fees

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

        def _parse_is_ffne(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_ffne = _parse_is_ffne(d.pop("is_ffne", UNSET))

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

        def _parse_is_billable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_billable = _parse_is_billable(d.pop("is_billable", UNSET))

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

        def _parse_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_fees = _parse_total_fees(d.pop("total_fees", UNSET))

        def _parse_current_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_total_fees = _parse_current_total_fees(d.pop("current_total_fees", UNSET))

        annex_item = cls(
            invoice=invoice,
            item=item,
            annex=annex,
            annex_display=annex_display,
            is_ffne=is_ffne,
            previous_progress=previous_progress,
            current_progress=current_progress,
            amount=amount,
            is_billable=is_billable,
            past_billed_amount=past_billed_amount,
            production_progress=production_progress,
            planned_amount=planned_amount,
            client_fee_pct=client_fee_pct,
            total_fees=total_fees,
            current_total_fees=current_total_fees,
        )

        annex_item.additional_properties = d
        return annex_item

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
