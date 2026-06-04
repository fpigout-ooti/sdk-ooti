from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanPhaseInput")


@_attrs_define
class PlanPhaseInput:
    """
    Attributes:
        id (int | None | Unset):
        is_active (bool | None | Unset):
        is_immediate (bool | None | Unset):
        project_phase (int | None | Unset):
        zone_phase (int | None | Unset):
        progress (float | None | Unset):
        latest_revision_date (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    is_immediate: bool | None | Unset = UNSET
    project_phase: int | None | Unset = UNSET
    zone_phase: int | None | Unset = UNSET
    progress: float | None | Unset = UNSET
    latest_revision_date: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        is_immediate: bool | None | Unset
        if isinstance(self.is_immediate, Unset):
            is_immediate = UNSET
        else:
            is_immediate = self.is_immediate

        project_phase: int | None | Unset
        if isinstance(self.project_phase, Unset):
            project_phase = UNSET
        else:
            project_phase = self.project_phase

        zone_phase: int | None | Unset
        if isinstance(self.zone_phase, Unset):
            zone_phase = UNSET
        else:
            zone_phase = self.zone_phase

        progress: float | None | Unset
        if isinstance(self.progress, Unset):
            progress = UNSET
        else:
            progress = self.progress

        latest_revision_date: None | str | Unset
        if isinstance(self.latest_revision_date, Unset):
            latest_revision_date = UNSET
        else:
            latest_revision_date = self.latest_revision_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if is_immediate is not UNSET:
            field_dict["is_immediate"] = is_immediate
        if project_phase is not UNSET:
            field_dict["project_phase"] = project_phase
        if zone_phase is not UNSET:
            field_dict["zone_phase"] = zone_phase
        if progress is not UNSET:
            field_dict["progress"] = progress
        if latest_revision_date is not UNSET:
            field_dict["latest_revision_date"] = latest_revision_date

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

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_is_immediate(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_immediate = _parse_is_immediate(d.pop("is_immediate", UNSET))

        def _parse_project_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project_phase = _parse_project_phase(d.pop("project_phase", UNSET))

        def _parse_zone_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        zone_phase = _parse_zone_phase(d.pop("zone_phase", UNSET))

        def _parse_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress = _parse_progress(d.pop("progress", UNSET))

        def _parse_latest_revision_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        latest_revision_date = _parse_latest_revision_date(d.pop("latest_revision_date", UNSET))

        plan_phase_input = cls(
            id=id,
            is_active=is_active,
            is_immediate=is_immediate,
            project_phase=project_phase,
            zone_phase=zone_phase,
            progress=progress,
            latest_revision_date=latest_revision_date,
        )

        plan_phase_input.additional_properties = d
        return plan_phase_input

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
