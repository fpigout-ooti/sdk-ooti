from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.timelogs_timeoff_requests_action_create_body_is_validated import (
    TimelogsTimeoffRequestsActionCreateBodyIsValidated,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TimelogsTimeoffRequestsActionCreateBody")


@_attrs_define
class TimelogsTimeoffRequestsActionCreateBody:
    """
    Attributes:
        pk_list (list[int] | Unset):
        is_validated (TimelogsTimeoffRequestsActionCreateBodyIsValidated | Unset):
        is_treated (bool | Unset):
    """

    pk_list: list[int] | Unset = UNSET
    is_validated: TimelogsTimeoffRequestsActionCreateBodyIsValidated | Unset = UNSET
    is_treated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pk_list: list[int] | Unset = UNSET
        if not isinstance(self.pk_list, Unset):
            pk_list = self.pk_list

        is_validated: str | Unset = UNSET
        if not isinstance(self.is_validated, Unset):
            is_validated = self.is_validated.value

        is_treated = self.is_treated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pk_list is not UNSET:
            field_dict["pk_list"] = pk_list
        if is_validated is not UNSET:
            field_dict["is_validated"] = is_validated
        if is_treated is not UNSET:
            field_dict["is_treated"] = is_treated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pk_list = cast(list[int], d.pop("pk_list", UNSET))

        _is_validated = d.pop("is_validated", UNSET)
        is_validated: TimelogsTimeoffRequestsActionCreateBodyIsValidated | Unset
        if isinstance(_is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = TimelogsTimeoffRequestsActionCreateBodyIsValidated(_is_validated)

        is_treated = d.pop("is_treated", UNSET)

        timelogs_timeoff_requests_action_create_body = cls(
            pk_list=pk_list,
            is_validated=is_validated,
            is_treated=is_treated,
        )

        timelogs_timeoff_requests_action_create_body.additional_properties = d
        return timelogs_timeoff_requests_action_create_body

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
