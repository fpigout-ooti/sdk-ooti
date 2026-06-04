from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectPhaseTaskTemplateListInputRequest")


@_attrs_define
class ProjectPhaseTaskTemplateListInputRequest:
    """Parse the apply task template params

    Attributes:
        task_template_list (int | None | Unset):
    """

    task_template_list: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        task_template_list: int | None | Unset
        if isinstance(self.task_template_list, Unset):
            task_template_list = UNSET
        else:
            task_template_list = self.task_template_list

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if task_template_list is not UNSET:
            field_dict["task_template_list"] = task_template_list

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_task_template_list(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        task_template_list = _parse_task_template_list(d.pop("task_template_list", UNSET))

        project_phase_task_template_list_input_request = cls(
            task_template_list=task_template_list,
        )

        project_phase_task_template_list_input_request.additional_properties = d
        return project_phase_task_template_list_input_request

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
