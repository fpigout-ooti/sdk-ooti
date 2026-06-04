from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FFNEItem")


@_attrs_define
class FFNEItem:
    """
    Attributes:
        invoice (int | None | Unset):
        fee (int | None | Unset):
        fee_display (None | str | Unset):
        item (int | None | Unset):
        previous_progress (float | None | Unset):
        current_progress (float | None | Unset):
        amount (float | None | Unset):
        total_fees (float | None | Unset):
        current_fees_amount (float | None | Unset):
        past_billed_amount (float | None | Unset):
        is_billable (bool | None | Unset):
        is_mockup (bool | None | Unset):
        production_progress (None | str | Unset):
        client_fee_pct (float | None | Unset):
        current_total_fees (float | None | Unset):
    """

    invoice: int | None | Unset = UNSET
    fee: int | None | Unset = UNSET
    fee_display: None | str | Unset = UNSET
    item: int | None | Unset = UNSET
    previous_progress: float | None | Unset = UNSET
    current_progress: float | None | Unset = UNSET
    amount: float | None | Unset = UNSET
    total_fees: float | None | Unset = UNSET
    current_fees_amount: float | None | Unset = UNSET
    past_billed_amount: float | None | Unset = UNSET
    is_billable: bool | None | Unset = UNSET
    is_mockup: bool | None | Unset = UNSET
    production_progress: None | str | Unset = UNSET
    client_fee_pct: float | None | Unset = UNSET
    current_total_fees: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice: int | None | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        else:
            invoice = self.invoice

        fee: int | None | Unset
        if isinstance(self.fee, Unset):
            fee = UNSET
        else:
            fee = self.fee

        fee_display: None | str | Unset
        if isinstance(self.fee_display, Unset):
            fee_display = UNSET
        else:
            fee_display = self.fee_display

        item: int | None | Unset
        if isinstance(self.item, Unset):
            item = UNSET
        else:
            item = self.item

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

        total_fees: float | None | Unset
        if isinstance(self.total_fees, Unset):
            total_fees = UNSET
        else:
            total_fees = self.total_fees

        current_fees_amount: float | None | Unset
        if isinstance(self.current_fees_amount, Unset):
            current_fees_amount = UNSET
        else:
            current_fees_amount = self.current_fees_amount

        past_billed_amount: float | None | Unset
        if isinstance(self.past_billed_amount, Unset):
            past_billed_amount = UNSET
        else:
            past_billed_amount = self.past_billed_amount

        is_billable: bool | None | Unset
        if isinstance(self.is_billable, Unset):
            is_billable = UNSET
        else:
            is_billable = self.is_billable

        is_mockup: bool | None | Unset
        if isinstance(self.is_mockup, Unset):
            is_mockup = UNSET
        else:
            is_mockup = self.is_mockup

        production_progress: None | str | Unset
        if isinstance(self.production_progress, Unset):
            production_progress = UNSET
        else:
            production_progress = self.production_progress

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
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if fee is not UNSET:
            field_dict["fee"] = fee
        if fee_display is not UNSET:
            field_dict["fee_display"] = fee_display
        if item is not UNSET:
            field_dict["item"] = item
        if previous_progress is not UNSET:
            field_dict["previous_progress"] = previous_progress
        if current_progress is not UNSET:
            field_dict["current_progress"] = current_progress
        if amount is not UNSET:
            field_dict["amount"] = amount
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees
        if current_fees_amount is not UNSET:
            field_dict["current_fees_amount"] = current_fees_amount
        if past_billed_amount is not UNSET:
            field_dict["past_billed_amount"] = past_billed_amount
        if is_billable is not UNSET:
            field_dict["is_billable"] = is_billable
        if is_mockup is not UNSET:
            field_dict["is_mockup"] = is_mockup
        if production_progress is not UNSET:
            field_dict["production_progress"] = production_progress
        if client_fee_pct is not UNSET:
            field_dict["client_fee_pct"] = client_fee_pct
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

        def _parse_fee(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fee = _parse_fee(d.pop("fee", UNSET))

        def _parse_fee_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fee_display = _parse_fee_display(d.pop("fee_display", UNSET))

        def _parse_item(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        item = _parse_item(d.pop("item", UNSET))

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

        def _parse_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_fees = _parse_total_fees(d.pop("total_fees", UNSET))

        def _parse_current_fees_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_fees_amount = _parse_current_fees_amount(d.pop("current_fees_amount", UNSET))

        def _parse_past_billed_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        past_billed_amount = _parse_past_billed_amount(d.pop("past_billed_amount", UNSET))

        def _parse_is_billable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_billable = _parse_is_billable(d.pop("is_billable", UNSET))

        def _parse_is_mockup(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_mockup = _parse_is_mockup(d.pop("is_mockup", UNSET))

        def _parse_production_progress(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        production_progress = _parse_production_progress(d.pop("production_progress", UNSET))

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

        ffne_item = cls(
            invoice=invoice,
            fee=fee,
            fee_display=fee_display,
            item=item,
            previous_progress=previous_progress,
            current_progress=current_progress,
            amount=amount,
            total_fees=total_fees,
            current_fees_amount=current_fees_amount,
            past_billed_amount=past_billed_amount,
            is_billable=is_billable,
            is_mockup=is_mockup,
            production_progress=production_progress,
            client_fee_pct=client_fee_pct,
            current_total_fees=current_total_fees,
        )

        ffne_item.additional_properties = d
        return ffne_item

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
