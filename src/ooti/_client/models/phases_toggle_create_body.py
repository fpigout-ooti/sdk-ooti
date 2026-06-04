from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.phases_toggle_create_body_type import PhasesToggleCreateBodyType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PhasesToggleCreateBody")


@_attrs_define
class PhasesToggleCreateBody:
    """
    Attributes:
        id (int | Unset):
        type_ (PhasesToggleCreateBodyType | Unset):
        is_active (str | Unset):
        obj_id (int | Unset):
    """

    id: int | Unset = UNSET
    type_: PhasesToggleCreateBodyType | Unset = UNSET
    is_active: str | Unset = UNSET
    obj_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        is_active = self.is_active

        obj_id = self.obj_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if obj_id is not UNSET:
            field_dict["obj_id"] = obj_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: PhasesToggleCreateBodyType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PhasesToggleCreateBodyType(_type_)

        is_active = d.pop("is_active", UNSET)

        obj_id = d.pop("obj_id", UNSET)

        phases_toggle_create_body = cls(
            id=id,
            type_=type_,
            is_active=is_active,
            obj_id=obj_id,
        )

        phases_toggle_create_body.additional_properties = d
        return phases_toggle_create_body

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
