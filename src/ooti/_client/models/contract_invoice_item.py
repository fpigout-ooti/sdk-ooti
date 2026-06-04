from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractInvoiceItem")


@_attrs_define
class ContractInvoiceItem:
    """
    Attributes:
        id (int | None | Unset):
        api_url (None | str | Unset):
        contract_item (int | None | Unset):
        display (None | str | Unset):
        order (int | None | Unset):
        amount (float | None | Unset):
        current_progress (float | None | Unset):
        is_billable (bool | None | Unset):
        past_billed_amount (float | None | Unset):
        previous_progress (float | None | Unset):
        production_progress (None | str | Unset):
        total_fees (float | None | Unset):
        contractor (None | str | Unset):
        contract_type (None | str | Unset):
        client_fee_pct (float | None | Unset):
        planned_amount (None | str | Unset):
        current_total_fees (float | None | Unset):
        billable (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    contract_item: int | None | Unset = UNSET
    display: None | str | Unset = UNSET
    order: int | None | Unset = UNSET
    amount: float | None | Unset = UNSET
    current_progress: float | None | Unset = UNSET
    is_billable: bool | None | Unset = UNSET
    past_billed_amount: float | None | Unset = UNSET
    previous_progress: float | None | Unset = UNSET
    production_progress: None | str | Unset = UNSET
    total_fees: float | None | Unset = UNSET
    contractor: None | str | Unset = UNSET
    contract_type: None | str | Unset = UNSET
    client_fee_pct: float | None | Unset = UNSET
    planned_amount: None | str | Unset = UNSET
    current_total_fees: float | None | Unset = UNSET
    billable: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        contract_item: int | None | Unset
        if isinstance(self.contract_item, Unset):
            contract_item = UNSET
        else:
            contract_item = self.contract_item

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        current_progress: float | None | Unset
        if isinstance(self.current_progress, Unset):
            current_progress = UNSET
        else:
            current_progress = self.current_progress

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

        previous_progress: float | None | Unset
        if isinstance(self.previous_progress, Unset):
            previous_progress = UNSET
        else:
            previous_progress = self.previous_progress

        production_progress: None | str | Unset
        if isinstance(self.production_progress, Unset):
            production_progress = UNSET
        else:
            production_progress = self.production_progress

        total_fees: float | None | Unset
        if isinstance(self.total_fees, Unset):
            total_fees = UNSET
        else:
            total_fees = self.total_fees

        contractor: None | str | Unset
        if isinstance(self.contractor, Unset):
            contractor = UNSET
        else:
            contractor = self.contractor

        contract_type: None | str | Unset
        if isinstance(self.contract_type, Unset):
            contract_type = UNSET
        else:
            contract_type = self.contract_type

        client_fee_pct: float | None | Unset
        if isinstance(self.client_fee_pct, Unset):
            client_fee_pct = UNSET
        else:
            client_fee_pct = self.client_fee_pct

        planned_amount: None | str | Unset
        if isinstance(self.planned_amount, Unset):
            planned_amount = UNSET
        else:
            planned_amount = self.planned_amount

        current_total_fees: float | None | Unset
        if isinstance(self.current_total_fees, Unset):
            current_total_fees = UNSET
        else:
            current_total_fees = self.current_total_fees

        billable: None | str | Unset
        if isinstance(self.billable, Unset):
            billable = UNSET
        else:
            billable = self.billable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if contract_item is not UNSET:
            field_dict["contract_item"] = contract_item
        if display is not UNSET:
            field_dict["display"] = display
        if order is not UNSET:
            field_dict["order"] = order
        if amount is not UNSET:
            field_dict["amount"] = amount
        if current_progress is not UNSET:
            field_dict["current_progress"] = current_progress
        if is_billable is not UNSET:
            field_dict["is_billable"] = is_billable
        if past_billed_amount is not UNSET:
            field_dict["past_billed_amount"] = past_billed_amount
        if previous_progress is not UNSET:
            field_dict["previous_progress"] = previous_progress
        if production_progress is not UNSET:
            field_dict["production_progress"] = production_progress
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees
        if contractor is not UNSET:
            field_dict["contractor"] = contractor
        if contract_type is not UNSET:
            field_dict["contract_type"] = contract_type
        if client_fee_pct is not UNSET:
            field_dict["client_fee_pct"] = client_fee_pct
        if planned_amount is not UNSET:
            field_dict["planned_amount"] = planned_amount
        if current_total_fees is not UNSET:
            field_dict["current_total_fees"] = current_total_fees
        if billable is not UNSET:
            field_dict["billable"] = billable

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

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_contract_item(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        contract_item = _parse_contract_item(d.pop("contract_item", UNSET))

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_current_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_progress = _parse_current_progress(d.pop("current_progress", UNSET))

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

        def _parse_previous_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        previous_progress = _parse_previous_progress(d.pop("previous_progress", UNSET))

        def _parse_production_progress(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        production_progress = _parse_production_progress(d.pop("production_progress", UNSET))

        def _parse_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_fees = _parse_total_fees(d.pop("total_fees", UNSET))

        def _parse_contractor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contractor = _parse_contractor(d.pop("contractor", UNSET))

        def _parse_contract_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_type = _parse_contract_type(d.pop("contract_type", UNSET))

        def _parse_client_fee_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        client_fee_pct = _parse_client_fee_pct(d.pop("client_fee_pct", UNSET))

        def _parse_planned_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        planned_amount = _parse_planned_amount(d.pop("planned_amount", UNSET))

        def _parse_current_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        current_total_fees = _parse_current_total_fees(d.pop("current_total_fees", UNSET))

        def _parse_billable(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billable = _parse_billable(d.pop("billable", UNSET))

        contract_invoice_item = cls(
            id=id,
            api_url=api_url,
            contract_item=contract_item,
            display=display,
            order=order,
            amount=amount,
            current_progress=current_progress,
            is_billable=is_billable,
            past_billed_amount=past_billed_amount,
            previous_progress=previous_progress,
            production_progress=production_progress,
            total_fees=total_fees,
            contractor=contractor,
            contract_type=contract_type,
            client_fee_pct=client_fee_pct,
            planned_amount=planned_amount,
            current_total_fees=current_total_fees,
            billable=billable,
        )

        contract_invoice_item.additional_properties = d
        return contract_invoice_item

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
