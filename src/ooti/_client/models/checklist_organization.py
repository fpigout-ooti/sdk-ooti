from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChecklistOrganization")


@_attrs_define
class ChecklistOrganization:
    """
    Attributes:
        siren (bool | None | Unset):
        name (bool | None | Unset):
        address (bool | None | Unset):
        legal_status (bool | None | Unset):
        share_capital (bool | None | Unset):
    """

    siren: bool | None | Unset = UNSET
    name: bool | None | Unset = UNSET
    address: bool | None | Unset = UNSET
    legal_status: bool | None | Unset = UNSET
    share_capital: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        siren: bool | None | Unset
        if isinstance(self.siren, Unset):
            siren = UNSET
        else:
            siren = self.siren

        name: bool | None | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        address: bool | None | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        legal_status: bool | None | Unset
        if isinstance(self.legal_status, Unset):
            legal_status = UNSET
        else:
            legal_status = self.legal_status

        share_capital: bool | None | Unset
        if isinstance(self.share_capital, Unset):
            share_capital = UNSET
        else:
            share_capital = self.share_capital

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if siren is not UNSET:
            field_dict["siren"] = siren
        if name is not UNSET:
            field_dict["name"] = name
        if address is not UNSET:
            field_dict["address"] = address
        if legal_status is not UNSET:
            field_dict["legal_status"] = legal_status
        if share_capital is not UNSET:
            field_dict["share_capital"] = share_capital

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_siren(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        siren = _parse_siren(d.pop("siren", UNSET))

        def _parse_name(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_address(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_legal_status(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        legal_status = _parse_legal_status(d.pop("legal_status", UNSET))

        def _parse_share_capital(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        share_capital = _parse_share_capital(d.pop("share_capital", UNSET))

        checklist_organization = cls(
            siren=siren,
            name=name,
            address=address,
            legal_status=legal_status,
            share_capital=share_capital,
        )

        checklist_organization.additional_properties = d
        return checklist_organization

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
