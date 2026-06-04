from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PhasesActionCreateBody")


@_attrs_define
class PhasesActionCreateBody:
    """
    Attributes:
        pk (list[int] | Unset):
        action (str | Unset):
        project (int | Unset):
    """

    pk: list[int] | Unset = UNSET
    action: str | Unset = UNSET
    project: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pk: list[int] | Unset = UNSET
        if not isinstance(self.pk, Unset):
            pk = self.pk

        action = self.action

        project = self.project

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pk is not UNSET:
            field_dict["pk"] = pk
        if action is not UNSET:
            field_dict["action"] = action
        if project is not UNSET:
            field_dict["project"] = project

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pk = cast(list[int], d.pop("pk", UNSET))

        action = d.pop("action", UNSET)

        project = d.pop("project", UNSET)

        phases_action_create_body = cls(
            pk=pk,
            action=action,
            project=project,
        )

        phases_action_create_body.additional_properties = d
        return phases_action_create_body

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
