from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TimeOffTypeOutput")


@_attrs_define
class TimeOffTypeOutput:
    """
    Attributes:
        api_url (None | str | Unset):
        color (None | str | Unset):
        deduct_from_balance (bool | None | Unset):
        display (None | str | Unset):
        id (int | None | Unset):
        is_archived (bool | None | Unset):
        is_default (bool | None | Unset):
        is_recuperation (bool | None | Unset):
        is_rtt (bool | None | Unset):
        is_unpaid (bool | None | Unset):
        is_exceptional (bool | None | Unset):
        name (None | str | Unset):
        name_en (None | str | Unset):
        name_fr (None | str | Unset):
        order (int | None | Unset):
    """

    api_url: None | str | Unset = UNSET
    color: None | str | Unset = UNSET
    deduct_from_balance: bool | None | Unset = UNSET
    display: None | str | Unset = UNSET
    id: int | None | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    is_default: bool | None | Unset = UNSET
    is_recuperation: bool | None | Unset = UNSET
    is_rtt: bool | None | Unset = UNSET
    is_unpaid: bool | None | Unset = UNSET
    is_exceptional: bool | None | Unset = UNSET
    name: None | str | Unset = UNSET
    name_en: None | str | Unset = UNSET
    name_fr: None | str | Unset = UNSET
    order: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        deduct_from_balance: bool | None | Unset
        if isinstance(self.deduct_from_balance, Unset):
            deduct_from_balance = UNSET
        else:
            deduct_from_balance = self.deduct_from_balance

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        is_default: bool | None | Unset
        if isinstance(self.is_default, Unset):
            is_default = UNSET
        else:
            is_default = self.is_default

        is_recuperation: bool | None | Unset
        if isinstance(self.is_recuperation, Unset):
            is_recuperation = UNSET
        else:
            is_recuperation = self.is_recuperation

        is_rtt: bool | None | Unset
        if isinstance(self.is_rtt, Unset):
            is_rtt = UNSET
        else:
            is_rtt = self.is_rtt

        is_unpaid: bool | None | Unset
        if isinstance(self.is_unpaid, Unset):
            is_unpaid = UNSET
        else:
            is_unpaid = self.is_unpaid

        is_exceptional: bool | None | Unset
        if isinstance(self.is_exceptional, Unset):
            is_exceptional = UNSET
        else:
            is_exceptional = self.is_exceptional

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        name_en: None | str | Unset
        if isinstance(self.name_en, Unset):
            name_en = UNSET
        else:
            name_en = self.name_en

        name_fr: None | str | Unset
        if isinstance(self.name_fr, Unset):
            name_fr = UNSET
        else:
            name_fr = self.name_fr

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if color is not UNSET:
            field_dict["color"] = color
        if deduct_from_balance is not UNSET:
            field_dict["deduct_from_balance"] = deduct_from_balance
        if display is not UNSET:
            field_dict["display"] = display
        if id is not UNSET:
            field_dict["id"] = id
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if is_recuperation is not UNSET:
            field_dict["is_recuperation"] = is_recuperation
        if is_rtt is not UNSET:
            field_dict["is_rtt"] = is_rtt
        if is_unpaid is not UNSET:
            field_dict["is_unpaid"] = is_unpaid
        if is_exceptional is not UNSET:
            field_dict["is_exceptional"] = is_exceptional
        if name is not UNSET:
            field_dict["name"] = name
        if name_en is not UNSET:
            field_dict["name_en"] = name_en
        if name_fr is not UNSET:
            field_dict["name_fr"] = name_fr
        if order is not UNSET:
            field_dict["order"] = order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))

        def _parse_deduct_from_balance(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deduct_from_balance = _parse_deduct_from_balance(d.pop("deduct_from_balance", UNSET))

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_is_archived(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_archived = _parse_is_archived(d.pop("is_archived", UNSET))

        def _parse_is_default(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_default = _parse_is_default(d.pop("is_default", UNSET))

        def _parse_is_recuperation(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_recuperation = _parse_is_recuperation(d.pop("is_recuperation", UNSET))

        def _parse_is_rtt(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_rtt = _parse_is_rtt(d.pop("is_rtt", UNSET))

        def _parse_is_unpaid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_unpaid = _parse_is_unpaid(d.pop("is_unpaid", UNSET))

        def _parse_is_exceptional(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_exceptional = _parse_is_exceptional(d.pop("is_exceptional", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_name_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_en = _parse_name_en(d.pop("name_en", UNSET))

        def _parse_name_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_fr = _parse_name_fr(d.pop("name_fr", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        time_off_type_output = cls(
            api_url=api_url,
            color=color,
            deduct_from_balance=deduct_from_balance,
            display=display,
            id=id,
            is_archived=is_archived,
            is_default=is_default,
            is_recuperation=is_recuperation,
            is_rtt=is_rtt,
            is_unpaid=is_unpaid,
            is_exceptional=is_exceptional,
            name=name,
            name_en=name_en,
            name_fr=name_fr,
            order=order,
        )

        time_off_type_output.additional_properties = d
        return time_off_type_output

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
