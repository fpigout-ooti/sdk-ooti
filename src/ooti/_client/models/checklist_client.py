from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChecklistClient")


@_attrs_define
class ChecklistClient:
    """
    Attributes:
        address (bool | None | Unset):
        billing_address (bool | None | Unset):
        business_vat_id (bool | None | Unset):
        delivery_address (bool | None | Unset):
        name (bool | None | Unset):
    """

    address: bool | None | Unset = UNSET
    billing_address: bool | None | Unset = UNSET
    business_vat_id: bool | None | Unset = UNSET
    delivery_address: bool | None | Unset = UNSET
    name: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address: bool | None | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        billing_address: bool | None | Unset
        if isinstance(self.billing_address, Unset):
            billing_address = UNSET
        else:
            billing_address = self.billing_address

        business_vat_id: bool | None | Unset
        if isinstance(self.business_vat_id, Unset):
            business_vat_id = UNSET
        else:
            business_vat_id = self.business_vat_id

        delivery_address: bool | None | Unset
        if isinstance(self.delivery_address, Unset):
            delivery_address = UNSET
        else:
            delivery_address = self.delivery_address

        name: bool | None | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if billing_address is not UNSET:
            field_dict["billing_address"] = billing_address
        if business_vat_id is not UNSET:
            field_dict["business_vat_id"] = business_vat_id
        if delivery_address is not UNSET:
            field_dict["delivery_address"] = delivery_address
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_address(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_billing_address(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        billing_address = _parse_billing_address(d.pop("billing_address", UNSET))

        def _parse_business_vat_id(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        business_vat_id = _parse_business_vat_id(d.pop("business_vat_id", UNSET))

        def _parse_delivery_address(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        delivery_address = _parse_delivery_address(d.pop("delivery_address", UNSET))

        def _parse_name(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        checklist_client = cls(
            address=address,
            billing_address=billing_address,
            business_vat_id=business_vat_id,
            delivery_address=delivery_address,
            name=name,
        )

        checklist_client.additional_properties = d
        return checklist_client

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
