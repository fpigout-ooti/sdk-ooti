from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.worklog_member_is_validated import WorklogMemberIsValidated
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorklogMember")


@_attrs_define
class WorklogMember:
    """
    Attributes:
        annex (int | None | Unset):
        annex_display (None | str | Unset):
        area (int | None | Unset):
        area_display (None | str | Unset):
        comments (None | str | Unset):
        comments_url (None | str | Unset):
        created_at (datetime.datetime | None | Unset):
        date (datetime.date | None | Unset):
        description (None | str | Unset):
        display_name (None | str | Unset):
        end_date (datetime.datetime | None | Unset):
        hours (float | None | Unset):
        hours_pct (float | None | Unset):
        hourslog (int | None | Unset):
        id (int | None | Unset):
        is_draft (bool | None | Unset):
        is_imported (bool | None | Unset):
        is_validated (WorklogMemberIsValidated | Unset): * `` - Aucun
            * `Y` - Validé
            * `N` - Refusé
        org (int | None | Unset):
        orguser (None | str | Unset):
        orguser_display (None | str | Unset):
        pct (None | str | Unset):
        phase (int | None | Unset):
        phase_display (None | str | Unset):
        phase_display_fr (None | str | Unset):
        plan (int | None | Unset):
        plan_display (None | str | Unset):
        project (int | None | Unset):
        project_display (None | str | Unset):
        start_date (datetime.datetime | None | Unset):
        task (int | None | Unset):
        task_display (None | str | Unset):
        team (int | None | Unset):
        team_display (None | str | Unset):
        type_ (int | None | Unset):
        type_display (None | str | Unset):
        type_display_en (None | str | Unset):
        type_display_fr (None | str | Unset):
        week (None | str | Unset):
        zone (int | None | Unset):
        zone_display (None | str | Unset):
        validated_by_details (None | str | Unset):
    """

    annex: int | None | Unset = UNSET
    annex_display: None | str | Unset = UNSET
    area: int | None | Unset = UNSET
    area_display: None | str | Unset = UNSET
    comments: None | str | Unset = UNSET
    comments_url: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    date: datetime.date | None | Unset = UNSET
    description: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    end_date: datetime.datetime | None | Unset = UNSET
    hours: float | None | Unset = UNSET
    hours_pct: float | None | Unset = UNSET
    hourslog: int | None | Unset = UNSET
    id: int | None | Unset = UNSET
    is_draft: bool | None | Unset = UNSET
    is_imported: bool | None | Unset = UNSET
    is_validated: WorklogMemberIsValidated | Unset = UNSET
    org: int | None | Unset = UNSET
    orguser: None | str | Unset = UNSET
    orguser_display: None | str | Unset = UNSET
    pct: None | str | Unset = UNSET
    phase: int | None | Unset = UNSET
    phase_display: None | str | Unset = UNSET
    phase_display_fr: None | str | Unset = UNSET
    plan: int | None | Unset = UNSET
    plan_display: None | str | Unset = UNSET
    project: int | None | Unset = UNSET
    project_display: None | str | Unset = UNSET
    start_date: datetime.datetime | None | Unset = UNSET
    task: int | None | Unset = UNSET
    task_display: None | str | Unset = UNSET
    team: int | None | Unset = UNSET
    team_display: None | str | Unset = UNSET
    type_: int | None | Unset = UNSET
    type_display: None | str | Unset = UNSET
    type_display_en: None | str | Unset = UNSET
    type_display_fr: None | str | Unset = UNSET
    week: None | str | Unset = UNSET
    zone: int | None | Unset = UNSET
    zone_display: None | str | Unset = UNSET
    validated_by_details: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        annex: int | None | Unset
        if isinstance(self.annex, Unset):
            annex = UNSET
        else:
            annex = self.annex

        annex_display: None | str | Unset
        if isinstance(self.annex_display, Unset):
            annex_display = UNSET
        else:
            annex_display = self.annex_display

        area: int | None | Unset
        if isinstance(self.area, Unset):
            area = UNSET
        else:
            area = self.area

        area_display: None | str | Unset
        if isinstance(self.area_display, Unset):
            area_display = UNSET
        else:
            area_display = self.area_display

        comments: None | str | Unset
        if isinstance(self.comments, Unset):
            comments = UNSET
        else:
            comments = self.comments

        comments_url: None | str | Unset
        if isinstance(self.comments_url, Unset):
            comments_url = UNSET
        else:
            comments_url = self.comments_url

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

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

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.datetime):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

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

        hourslog: int | None | Unset
        if isinstance(self.hourslog, Unset):
            hourslog = UNSET
        else:
            hourslog = self.hourslog

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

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

        org: int | None | Unset
        if isinstance(self.org, Unset):
            org = UNSET
        else:
            org = self.org

        orguser: None | str | Unset
        if isinstance(self.orguser, Unset):
            orguser = UNSET
        else:
            orguser = self.orguser

        orguser_display: None | str | Unset
        if isinstance(self.orguser_display, Unset):
            orguser_display = UNSET
        else:
            orguser_display = self.orguser_display

        pct: None | str | Unset
        if isinstance(self.pct, Unset):
            pct = UNSET
        else:
            pct = self.pct

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        phase_display: None | str | Unset
        if isinstance(self.phase_display, Unset):
            phase_display = UNSET
        else:
            phase_display = self.phase_display

        phase_display_fr: None | str | Unset
        if isinstance(self.phase_display_fr, Unset):
            phase_display_fr = UNSET
        else:
            phase_display_fr = self.phase_display_fr

        plan: int | None | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        else:
            plan = self.plan

        plan_display: None | str | Unset
        if isinstance(self.plan_display, Unset):
            plan_display = UNSET
        else:
            plan_display = self.plan_display

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        project_display: None | str | Unset
        if isinstance(self.project_display, Unset):
            project_display = UNSET
        else:
            project_display = self.project_display

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.datetime):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        task: int | None | Unset
        if isinstance(self.task, Unset):
            task = UNSET
        else:
            task = self.task

        task_display: None | str | Unset
        if isinstance(self.task_display, Unset):
            task_display = UNSET
        else:
            task_display = self.task_display

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        team_display: None | str | Unset
        if isinstance(self.team_display, Unset):
            team_display = UNSET
        else:
            team_display = self.team_display

        type_: int | None | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        type_display: None | str | Unset
        if isinstance(self.type_display, Unset):
            type_display = UNSET
        else:
            type_display = self.type_display

        type_display_en: None | str | Unset
        if isinstance(self.type_display_en, Unset):
            type_display_en = UNSET
        else:
            type_display_en = self.type_display_en

        type_display_fr: None | str | Unset
        if isinstance(self.type_display_fr, Unset):
            type_display_fr = UNSET
        else:
            type_display_fr = self.type_display_fr

        week: None | str | Unset
        if isinstance(self.week, Unset):
            week = UNSET
        else:
            week = self.week

        zone: int | None | Unset
        if isinstance(self.zone, Unset):
            zone = UNSET
        else:
            zone = self.zone

        zone_display: None | str | Unset
        if isinstance(self.zone_display, Unset):
            zone_display = UNSET
        else:
            zone_display = self.zone_display

        validated_by_details: None | str | Unset
        if isinstance(self.validated_by_details, Unset):
            validated_by_details = UNSET
        else:
            validated_by_details = self.validated_by_details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if annex is not UNSET:
            field_dict["annex"] = annex
        if annex_display is not UNSET:
            field_dict["annex_display"] = annex_display
        if area is not UNSET:
            field_dict["area"] = area
        if area_display is not UNSET:
            field_dict["area_display"] = area_display
        if comments is not UNSET:
            field_dict["comments"] = comments
        if comments_url is not UNSET:
            field_dict["comments_url"] = comments_url
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if date is not UNSET:
            field_dict["date"] = date
        if description is not UNSET:
            field_dict["description"] = description
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if hours is not UNSET:
            field_dict["hours"] = hours
        if hours_pct is not UNSET:
            field_dict["hours_pct"] = hours_pct
        if hourslog is not UNSET:
            field_dict["hourslog"] = hourslog
        if id is not UNSET:
            field_dict["id"] = id
        if is_draft is not UNSET:
            field_dict["is_draft"] = is_draft
        if is_imported is not UNSET:
            field_dict["is_imported"] = is_imported
        if is_validated is not UNSET:
            field_dict["is_validated"] = is_validated
        if org is not UNSET:
            field_dict["org"] = org
        if orguser is not UNSET:
            field_dict["orguser"] = orguser
        if orguser_display is not UNSET:
            field_dict["orguser_display"] = orguser_display
        if pct is not UNSET:
            field_dict["pct"] = pct
        if phase is not UNSET:
            field_dict["phase"] = phase
        if phase_display is not UNSET:
            field_dict["phase_display"] = phase_display
        if phase_display_fr is not UNSET:
            field_dict["phase_display_fr"] = phase_display_fr
        if plan is not UNSET:
            field_dict["plan"] = plan
        if plan_display is not UNSET:
            field_dict["plan_display"] = plan_display
        if project is not UNSET:
            field_dict["project"] = project
        if project_display is not UNSET:
            field_dict["project_display"] = project_display
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if task is not UNSET:
            field_dict["task"] = task
        if task_display is not UNSET:
            field_dict["task_display"] = task_display
        if team is not UNSET:
            field_dict["team"] = team
        if team_display is not UNSET:
            field_dict["team_display"] = team_display
        if type_ is not UNSET:
            field_dict["type"] = type_
        if type_display is not UNSET:
            field_dict["type_display"] = type_display
        if type_display_en is not UNSET:
            field_dict["type_display_en"] = type_display_en
        if type_display_fr is not UNSET:
            field_dict["type_display_fr"] = type_display_fr
        if week is not UNSET:
            field_dict["week"] = week
        if zone is not UNSET:
            field_dict["zone"] = zone
        if zone_display is not UNSET:
            field_dict["zone_display"] = zone_display
        if validated_by_details is not UNSET:
            field_dict["validated_by_details"] = validated_by_details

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

        def _parse_annex_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        annex_display = _parse_annex_display(d.pop("annex_display", UNSET))

        def _parse_area(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        area = _parse_area(d.pop("area", UNSET))

        def _parse_area_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        area_display = _parse_area_display(d.pop("area_display", UNSET))

        def _parse_comments(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments = _parse_comments(d.pop("comments", UNSET))

        def _parse_comments_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments_url = _parse_comments_url(d.pop("comments_url", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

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

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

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

        def _parse_hourslog(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        hourslog = _parse_hourslog(d.pop("hourslog", UNSET))

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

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
        is_validated: WorklogMemberIsValidated | Unset
        if isinstance(_is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = WorklogMemberIsValidated(_is_validated)

        def _parse_org(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        org = _parse_org(d.pop("org", UNSET))

        def _parse_orguser(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser = _parse_orguser(d.pop("orguser", UNSET))

        def _parse_orguser_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_display = _parse_orguser_display(d.pop("orguser_display", UNSET))

        def _parse_pct(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pct = _parse_pct(d.pop("pct", UNSET))

        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_phase_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phase_display = _parse_phase_display(d.pop("phase_display", UNSET))

        def _parse_phase_display_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phase_display_fr = _parse_phase_display_fr(d.pop("phase_display_fr", UNSET))

        def _parse_plan(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))

        def _parse_plan_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_display = _parse_plan_display(d.pop("plan_display", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_project_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_display = _parse_project_display(d.pop("project_display", UNSET))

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

        def _parse_task(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        task = _parse_task(d.pop("task", UNSET))

        def _parse_task_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        task_display = _parse_task_display(d.pop("task_display", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_team_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_display = _parse_team_display(d.pop("team_display", UNSET))

        def _parse_type_(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_type_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display = _parse_type_display(d.pop("type_display", UNSET))

        def _parse_type_display_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display_en = _parse_type_display_en(d.pop("type_display_en", UNSET))

        def _parse_type_display_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display_fr = _parse_type_display_fr(d.pop("type_display_fr", UNSET))

        def _parse_week(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        week = _parse_week(d.pop("week", UNSET))

        def _parse_zone(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        zone = _parse_zone(d.pop("zone", UNSET))

        def _parse_zone_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zone_display = _parse_zone_display(d.pop("zone_display", UNSET))

        def _parse_validated_by_details(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        validated_by_details = _parse_validated_by_details(d.pop("validated_by_details", UNSET))

        worklog_member = cls(
            annex=annex,
            annex_display=annex_display,
            area=area,
            area_display=area_display,
            comments=comments,
            comments_url=comments_url,
            created_at=created_at,
            date=date,
            description=description,
            display_name=display_name,
            end_date=end_date,
            hours=hours,
            hours_pct=hours_pct,
            hourslog=hourslog,
            id=id,
            is_draft=is_draft,
            is_imported=is_imported,
            is_validated=is_validated,
            org=org,
            orguser=orguser,
            orguser_display=orguser_display,
            pct=pct,
            phase=phase,
            phase_display=phase_display,
            phase_display_fr=phase_display_fr,
            plan=plan,
            plan_display=plan_display,
            project=project,
            project_display=project_display,
            start_date=start_date,
            task=task,
            task_display=task_display,
            team=team,
            team_display=team_display,
            type_=type_,
            type_display=type_display,
            type_display_en=type_display_en,
            type_display_fr=type_display_fr,
            week=week,
            zone=zone,
            zone_display=zone_display,
            validated_by_details=validated_by_details,
        )

        worklog_member.additional_properties = d
        return worklog_member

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
