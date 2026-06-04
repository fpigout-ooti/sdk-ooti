from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreditItem")


@_attrs_define
class CreditItem:
    """
    Attributes:
        ref_code (None | str | Unset):
        ref_amount (None | str | Unset):
        ref_invoice (int | None | Unset):
        ref_invoice_type (None | str | Unset):
    """

    ref_code: None | str | Unset = UNSET
    ref_amount: None | str | Unset = UNSET
    ref_invoice: int | None | Unset = UNSET
    ref_invoice_type: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ref_code: None | str | Unset
        if isinstance(self.ref_code, Unset):
            ref_code = UNSET
        else:
            ref_code = self.ref_code

        ref_amount: None | str | Unset
        if isinstance(self.ref_amount, Unset):
            ref_amount = UNSET
        else:
            ref_amount = self.ref_amount

        ref_invoice: int | None | Unset
        if isinstance(self.ref_invoice, Unset):
            ref_invoice = UNSET
        else:
            ref_invoice = self.ref_invoice

        ref_invoice_type: None | str | Unset
        if isinstance(self.ref_invoice_type, Unset):
            ref_invoice_type = UNSET
        else:
            ref_invoice_type = self.ref_invoice_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ref_code is not UNSET:
            field_dict["ref_code"] = ref_code
        if ref_amount is not UNSET:
            field_dict["ref_amount"] = ref_amount
        if ref_invoice is not UNSET:
            field_dict["ref_invoice"] = ref_invoice
        if ref_invoice_type is not UNSET:
            field_dict["ref_invoice_type"] = ref_invoice_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_ref_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref_code = _parse_ref_code(d.pop("ref_code", UNSET))

        def _parse_ref_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref_amount = _parse_ref_amount(d.pop("ref_amount", UNSET))

        def _parse_ref_invoice(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ref_invoice = _parse_ref_invoice(d.pop("ref_invoice", UNSET))

        def _parse_ref_invoice_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref_invoice_type = _parse_ref_invoice_type(d.pop("ref_invoice_type", UNSET))

        credit_item = cls(
            ref_code=ref_code,
            ref_amount=ref_amount,
            ref_invoice=ref_invoice,
            ref_invoice_type=ref_invoice_type,
        )

        credit_item.additional_properties = d
        return credit_item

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
