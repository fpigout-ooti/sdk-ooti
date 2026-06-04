from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanRevision")


@_attrs_define
class PlanRevision:
    """
    Attributes:
        id (int | None | Unset):
        progress (float | None | Unset):
        date (datetime.date | None | Unset):
        plan_phase (int | None | Unset):
        project (None | str | Unset):
        reviewer (int | None | Unset):
        reviewer_display (None | str | Unset):
        validator (int | None | Unset):
        validator_display (None | str | Unset):
        api_url (None | str | Unset):
        phase (None | str | Unset):
        area (None | str | Unset):
        zone (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    progress: float | None | Unset = UNSET
    date: datetime.date | None | Unset = UNSET
    plan_phase: int | None | Unset = UNSET
    project: None | str | Unset = UNSET
    reviewer: int | None | Unset = UNSET
    reviewer_display: None | str | Unset = UNSET
    validator: int | None | Unset = UNSET
    validator_display: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    phase: None | str | Unset = UNSET
    area: None | str | Unset = UNSET
    zone: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        progress: float | None | Unset
        if isinstance(self.progress, Unset):
            progress = UNSET
        else:
            progress = self.progress

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        elif isinstance(self.date, datetime.date):
            date = self.date.isoformat()
        else:
            date = self.date

        plan_phase: int | None | Unset
        if isinstance(self.plan_phase, Unset):
            plan_phase = UNSET
        else:
            plan_phase = self.plan_phase

        project: None | str | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        reviewer: int | None | Unset
        if isinstance(self.reviewer, Unset):
            reviewer = UNSET
        else:
            reviewer = self.reviewer

        reviewer_display: None | str | Unset
        if isinstance(self.reviewer_display, Unset):
            reviewer_display = UNSET
        else:
            reviewer_display = self.reviewer_display

        validator: int | None | Unset
        if isinstance(self.validator, Unset):
            validator = UNSET
        else:
            validator = self.validator

        validator_display: None | str | Unset
        if isinstance(self.validator_display, Unset):
            validator_display = UNSET
        else:
            validator_display = self.validator_display

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        phase: None | str | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        area: None | str | Unset
        if isinstance(self.area, Unset):
            area = UNSET
        else:
            area = self.area

        zone: None | str | Unset
        if isinstance(self.zone, Unset):
            zone = UNSET
        else:
            zone = self.zone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if progress is not UNSET:
            field_dict["progress"] = progress
        if date is not UNSET:
            field_dict["date"] = date
        if plan_phase is not UNSET:
            field_dict["plan_phase"] = plan_phase
        if project is not UNSET:
            field_dict["project"] = project
        if reviewer is not UNSET:
            field_dict["reviewer"] = reviewer
        if reviewer_display is not UNSET:
            field_dict["reviewer_display"] = reviewer_display
        if validator is not UNSET:
            field_dict["validator"] = validator
        if validator_display is not UNSET:
            field_dict["validator_display"] = validator_display
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if phase is not UNSET:
            field_dict["phase"] = phase
        if area is not UNSET:
            field_dict["area"] = area
        if zone is not UNSET:
            field_dict["zone"] = zone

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

        def _parse_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress = _parse_progress(d.pop("progress", UNSET))

        def _parse_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_type_0 = datetime.date.fromisoformat(data)

                return date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date = _parse_date(d.pop("date", UNSET))

        def _parse_plan_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        plan_phase = _parse_plan_phase(d.pop("plan_phase", UNSET))

        def _parse_project(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_reviewer(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reviewer = _parse_reviewer(d.pop("reviewer", UNSET))

        def _parse_reviewer_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reviewer_display = _parse_reviewer_display(d.pop("reviewer_display", UNSET))

        def _parse_validator(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        validator = _parse_validator(d.pop("validator", UNSET))

        def _parse_validator_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        validator_display = _parse_validator_display(d.pop("validator_display", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_phase(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_area(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        area = _parse_area(d.pop("area", UNSET))

        def _parse_zone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zone = _parse_zone(d.pop("zone", UNSET))

        plan_revision = cls(
            id=id,
            progress=progress,
            date=date,
            plan_phase=plan_phase,
            project=project,
            reviewer=reviewer,
            reviewer_display=reviewer_display,
            validator=validator,
            validator_display=validator_display,
            api_url=api_url,
            phase=phase,
            area=area,
            zone=zone,
        )

        plan_revision.additional_properties = d
        return plan_revision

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
