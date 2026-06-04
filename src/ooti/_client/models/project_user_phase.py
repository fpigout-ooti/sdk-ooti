from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectUserPhase")


@_attrs_define
class ProjectUserPhase:
    """UserRelation hours_budgeted validation

    Attributes:
        id (int | None | Unset):
        api_url (None | str | Unset):
        phase (int | None | Unset):
        project_user (int | None | Unset):
        pct (float | None | Unset):
        is_locked (bool | None | Unset):
        mockup_pct (float | None | Unset):
        mockup_is_locked (bool | None | Unset):
        hours_actual (float | None | Unset):
        hours_budgeted (float | None | Unset):
        hours_allocated (float | None | Unset):
    """

    id: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    phase: int | None | Unset = UNSET
    project_user: int | None | Unset = UNSET
    pct: float | None | Unset = UNSET
    is_locked: bool | None | Unset = UNSET
    mockup_pct: float | None | Unset = UNSET
    mockup_is_locked: bool | None | Unset = UNSET
    hours_actual: float | None | Unset = UNSET
    hours_budgeted: float | None | Unset = UNSET
    hours_allocated: float | None | Unset = UNSET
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

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        project_user: int | None | Unset
        if isinstance(self.project_user, Unset):
            project_user = UNSET
        else:
            project_user = self.project_user

        pct: float | None | Unset
        if isinstance(self.pct, Unset):
            pct = UNSET
        else:
            pct = self.pct

        is_locked: bool | None | Unset
        if isinstance(self.is_locked, Unset):
            is_locked = UNSET
        else:
            is_locked = self.is_locked

        mockup_pct: float | None | Unset
        if isinstance(self.mockup_pct, Unset):
            mockup_pct = UNSET
        else:
            mockup_pct = self.mockup_pct

        mockup_is_locked: bool | None | Unset
        if isinstance(self.mockup_is_locked, Unset):
            mockup_is_locked = UNSET
        else:
            mockup_is_locked = self.mockup_is_locked

        hours_actual: float | None | Unset
        if isinstance(self.hours_actual, Unset):
            hours_actual = UNSET
        else:
            hours_actual = self.hours_actual

        hours_budgeted: float | None | Unset
        if isinstance(self.hours_budgeted, Unset):
            hours_budgeted = UNSET
        else:
            hours_budgeted = self.hours_budgeted

        hours_allocated: float | None | Unset
        if isinstance(self.hours_allocated, Unset):
            hours_allocated = UNSET
        else:
            hours_allocated = self.hours_allocated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if phase is not UNSET:
            field_dict["phase"] = phase
        if project_user is not UNSET:
            field_dict["project_user"] = project_user
        if pct is not UNSET:
            field_dict["pct"] = pct
        if is_locked is not UNSET:
            field_dict["is_locked"] = is_locked
        if mockup_pct is not UNSET:
            field_dict["mockup_pct"] = mockup_pct
        if mockup_is_locked is not UNSET:
            field_dict["mockup_is_locked"] = mockup_is_locked
        if hours_actual is not UNSET:
            field_dict["hours_actual"] = hours_actual
        if hours_budgeted is not UNSET:
            field_dict["hours_budgeted"] = hours_budgeted
        if hours_allocated is not UNSET:
            field_dict["hours_allocated"] = hours_allocated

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

        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_project_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project_user = _parse_project_user(d.pop("project_user", UNSET))

        def _parse_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pct = _parse_pct(d.pop("pct", UNSET))

        def _parse_is_locked(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_locked = _parse_is_locked(d.pop("is_locked", UNSET))

        def _parse_mockup_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mockup_pct = _parse_mockup_pct(d.pop("mockup_pct", UNSET))

        def _parse_mockup_is_locked(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mockup_is_locked = _parse_mockup_is_locked(d.pop("mockup_is_locked", UNSET))

        def _parse_hours_actual(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hours_actual = _parse_hours_actual(d.pop("hours_actual", UNSET))

        def _parse_hours_budgeted(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hours_budgeted = _parse_hours_budgeted(d.pop("hours_budgeted", UNSET))

        def _parse_hours_allocated(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hours_allocated = _parse_hours_allocated(d.pop("hours_allocated", UNSET))

        project_user_phase = cls(
            id=id,
            api_url=api_url,
            phase=phase,
            project_user=project_user,
            pct=pct,
            is_locked=is_locked,
            mockup_pct=mockup_pct,
            mockup_is_locked=mockup_is_locked,
            hours_actual=hours_actual,
            hours_budgeted=hours_budgeted,
            hours_allocated=hours_allocated,
        )

        project_user_phase.additional_properties = d
        return project_user_phase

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
