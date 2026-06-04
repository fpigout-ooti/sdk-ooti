from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.worklog_input_is_validated import WorklogInputIsValidated
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorklogInput")


@_attrs_define
class WorklogInput:
    """
    Attributes:
        annex (int | None | Unset):
        area (int | None | Unset):
        hourslog (int | None | Unset):
        org (int | None | Unset):
        orguser (int | None | Unset):
        phase (int | None | Unset):
        pct (None | str | Unset):
        plan (int | None | Unset):
        project (int | None | Unset):
        task (int | None | Unset):
        team (int | None | Unset):
        type_ (int | None | Unset):
        zone (int | None | Unset):
        date (datetime.date | None | Unset):
        description (None | str | Unset):
        hours (float | None | Unset):
        hours_pct (float | None | Unset):
        is_draft (bool | None | Unset):  Default: True.
        is_imported (bool | None | Unset):
        is_validated (WorklogInputIsValidated | Unset): * `` - Aucun
            * `Y` - Validé
            * `N` - Refusé
        start_date (datetime.datetime | None | Unset):
        end_date (datetime.datetime | None | Unset):
        week (int | None | Unset):
        project_team (None | str | Unset):
    """

    annex: int | None | Unset = UNSET
    area: int | None | Unset = UNSET
    hourslog: int | None | Unset = UNSET
    org: int | None | Unset = UNSET
    orguser: int | None | Unset = UNSET
    phase: int | None | Unset = UNSET
    pct: None | str | Unset = UNSET
    plan: int | None | Unset = UNSET
    project: int | None | Unset = UNSET
    task: int | None | Unset = UNSET
    team: int | None | Unset = UNSET
    type_: int | None | Unset = UNSET
    zone: int | None | Unset = UNSET
    date: datetime.date | None | Unset = UNSET
    description: None | str | Unset = UNSET
    hours: float | None | Unset = UNSET
    hours_pct: float | None | Unset = UNSET
    is_draft: bool | None | Unset = True
    is_imported: bool | None | Unset = UNSET
    is_validated: WorklogInputIsValidated | Unset = UNSET
    start_date: datetime.datetime | None | Unset = UNSET
    end_date: datetime.datetime | None | Unset = UNSET
    week: int | None | Unset = UNSET
    project_team: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        annex: int | None | Unset
        if isinstance(self.annex, Unset):
            annex = UNSET
        else:
            annex = self.annex

        area: int | None | Unset
        if isinstance(self.area, Unset):
            area = UNSET
        else:
            area = self.area

        hourslog: int | None | Unset
        if isinstance(self.hourslog, Unset):
            hourslog = UNSET
        else:
            hourslog = self.hourslog

        org: int | None | Unset
        if isinstance(self.org, Unset):
            org = UNSET
        else:
            org = self.org

        orguser: int | None | Unset
        if isinstance(self.orguser, Unset):
            orguser = UNSET
        else:
            orguser = self.orguser

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        pct: None | str | Unset
        if isinstance(self.pct, Unset):
            pct = UNSET
        else:
            pct = self.pct

        plan: int | None | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        else:
            plan = self.plan

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        task: int | None | Unset
        if isinstance(self.task, Unset):
            task = UNSET
        else:
            task = self.task

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        type_: int | None | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        zone: int | None | Unset
        if isinstance(self.zone, Unset):
            zone = UNSET
        else:
            zone = self.zone

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        elif isinstance(self.date, datetime.date):
            date = self.date.isoformat()
        else:
            date = self.date

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        hours: float | None | Unset
        if isinstance(self.hours, Unset):
            hours = UNSET
        else:
            hours = self.hours

        hours_pct: float | None | Unset
        if isinstance(self.hours_pct, Unset):
            hours_pct = UNSET
        else:
            hours_pct = self.hours_pct

        is_draft: bool | None | Unset
        if isinstance(self.is_draft, Unset):
            is_draft = UNSET
        else:
            is_draft = self.is_draft

        is_imported: bool | None | Unset
        if isinstance(self.is_imported, Unset):
            is_imported = UNSET
        else:
            is_imported = self.is_imported

        is_validated: str | Unset = UNSET
        if not isinstance(self.is_validated, Unset):
            is_validated = self.is_validated.value

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.datetime):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.datetime):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        week: int | None | Unset
        if isinstance(self.week, Unset):
            week = UNSET
        else:
            week = self.week

        project_team: None | str | Unset
        if isinstance(self.project_team, Unset):
            project_team = UNSET
        else:
            project_team = self.project_team

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if annex is not UNSET:
            field_dict["annex"] = annex
        if area is not UNSET:
            field_dict["area"] = area
        if hourslog is not UNSET:
            field_dict["hourslog"] = hourslog
        if org is not UNSET:
            field_dict["org"] = org
        if orguser is not UNSET:
            field_dict["orguser"] = orguser
        if phase is not UNSET:
            field_dict["phase"] = phase
        if pct is not UNSET:
            field_dict["pct"] = pct
        if plan is not UNSET:
            field_dict["plan"] = plan
        if project is not UNSET:
            field_dict["project"] = project
        if task is not UNSET:
            field_dict["task"] = task
        if team is not UNSET:
            field_dict["team"] = team
        if type_ is not UNSET:
            field_dict["type"] = type_
        if zone is not UNSET:
            field_dict["zone"] = zone
        if date is not UNSET:
            field_dict["date"] = date
        if description is not UNSET:
            field_dict["description"] = description
        if hours is not UNSET:
            field_dict["hours"] = hours
        if hours_pct is not UNSET:
            field_dict["hours_pct"] = hours_pct
        if is_draft is not UNSET:
            field_dict["is_draft"] = is_draft
        if is_imported is not UNSET:
            field_dict["is_imported"] = is_imported
        if is_validated is not UNSET:
            field_dict["is_validated"] = is_validated
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if week is not UNSET:
            field_dict["week"] = week
        if project_team is not UNSET:
            field_dict["project_team"] = project_team

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_annex(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        annex = _parse_annex(d.pop("annex", UNSET))

        def _parse_area(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        area = _parse_area(d.pop("area", UNSET))

        def _parse_hourslog(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        hourslog = _parse_hourslog(d.pop("hourslog", UNSET))

        def _parse_org(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        org = _parse_org(d.pop("org", UNSET))

        def _parse_orguser(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        orguser = _parse_orguser(d.pop("orguser", UNSET))

        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_pct(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pct = _parse_pct(d.pop("pct", UNSET))

        def _parse_plan(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_task(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        task = _parse_task(d.pop("task", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_type_(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_zone(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        zone = _parse_zone(d.pop("zone", UNSET))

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

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hours = _parse_hours(d.pop("hours", UNSET))

        def _parse_hours_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hours_pct = _parse_hours_pct(d.pop("hours_pct", UNSET))

        def _parse_is_draft(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_draft = _parse_is_draft(d.pop("is_draft", UNSET))

        def _parse_is_imported(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_imported = _parse_is_imported(d.pop("is_imported", UNSET))

        _is_validated = d.pop("is_validated", UNSET)
        is_validated: WorklogInputIsValidated | Unset
        if isinstance(_is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = WorklogInputIsValidated(_is_validated)

        def _parse_start_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.datetime.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_date = _parse_start_date(d.pop("start_date", UNSET))

        def _parse_end_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.datetime.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        end_date = _parse_end_date(d.pop("end_date", UNSET))

        def _parse_week(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        week = _parse_week(d.pop("week", UNSET))

        def _parse_project_team(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_team = _parse_project_team(d.pop("project_team", UNSET))

        worklog_input = cls(
            annex=annex,
            area=area,
            hourslog=hourslog,
            org=org,
            orguser=orguser,
            phase=phase,
            pct=pct,
            plan=plan,
            project=project,
            task=task,
            team=team,
            type_=type_,
            zone=zone,
            date=date,
            description=description,
            hours=hours,
            hours_pct=hours_pct,
            is_draft=is_draft,
            is_imported=is_imported,
            is_validated=is_validated,
            start_date=start_date,
            end_date=end_date,
            week=week,
            project_team=project_team,
        )

        worklog_input.additional_properties = d
        return worklog_input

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
