from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.task_queryset_output_priority import TaskQuerysetOutputPriority
from ..models.task_queryset_output_status import TaskQuerysetOutputStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="TaskQuerysetOutput")


@_attrs_define
class TaskQuerysetOutput:
    """
    Attributes:
        pk (int | None | Unset):
        absolute_url (None | str | Unset):
        api_url (None | str | Unset):
        project_url (None | str | Unset):
        creator (int | None | Unset):
        creator_display (None | str | Unset):
        assigned_to (int | None | Unset):
        assigned_to_display (None | str | Unset):
        project (int | None | Unset):
        project_display (None | str | Unset):
        team (int | None | Unset):
        title (None | str | Unset):
        is_archived (bool | None | Unset):
        is_logged (bool | None | Unset):
        code (None | str | Unset):
        due_date (datetime.date | None | Unset):
        completed_at (datetime.datetime | None | Unset):
        description (None | str | Unset):
        is_assigned (None | str | Unset):
        is_completed (bool | None | Unset):
        order (int | None | Unset):
        list_ (int | None | Unset):
        list_display (None | str | Unset):
        priority (TaskQuerysetOutputPriority | Unset): * `0` - Aucun
            * `1` - basse
            * `2` - Moyenne
            * `3` - Haute
            * `4` - Urgent
        priority_display (None | str | Unset):
        status (TaskQuerysetOutputStatus | Unset): * `not_started` - À venir
            * `up_next` - Suivant
            * `in_progress` - En cours
            * `review` - Validation
            * `done` - Terminé
            * `blocked` - Bloqué
            * `someday` - Un jour
            * `canceled` - Annulé
        status_display (None | str | Unset):
        is_overdue (None | str | Unset):
        is_due_today (None | str | Unset):
        assigned_to_photo (None | str | Unset):
        estimate (float | None | Unset):
        labels (list[int | None] | None | Unset):
        labels_tags (None | str | Unset):
        is_private (bool | None | Unset):
        hours_actual (None | str | Unset):
        phase (int | None | Unset):
        annex (int | None | Unset):
    """

    pk: int | None | Unset = UNSET
    absolute_url: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    project_url: None | str | Unset = UNSET
    creator: int | None | Unset = UNSET
    creator_display: None | str | Unset = UNSET
    assigned_to: int | None | Unset = UNSET
    assigned_to_display: None | str | Unset = UNSET
    project: int | None | Unset = UNSET
    project_display: None | str | Unset = UNSET
    team: int | None | Unset = UNSET
    title: None | str | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    is_logged: bool | None | Unset = UNSET
    code: None | str | Unset = UNSET
    due_date: datetime.date | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    description: None | str | Unset = UNSET
    is_assigned: None | str | Unset = UNSET
    is_completed: bool | None | Unset = UNSET
    order: int | None | Unset = UNSET
    list_: int | None | Unset = UNSET
    list_display: None | str | Unset = UNSET
    priority: TaskQuerysetOutputPriority | Unset = UNSET
    priority_display: None | str | Unset = UNSET
    status: TaskQuerysetOutputStatus | Unset = UNSET
    status_display: None | str | Unset = UNSET
    is_overdue: None | str | Unset = UNSET
    is_due_today: None | str | Unset = UNSET
    assigned_to_photo: None | str | Unset = UNSET
    estimate: float | None | Unset = UNSET
    labels: list[int | None] | None | Unset = UNSET
    labels_tags: None | str | Unset = UNSET
    is_private: bool | None | Unset = UNSET
    hours_actual: None | str | Unset = UNSET
    phase: int | None | Unset = UNSET
    annex: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        absolute_url: None | str | Unset
        if isinstance(self.absolute_url, Unset):
            absolute_url = UNSET
        else:
            absolute_url = self.absolute_url

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        project_url: None | str | Unset
        if isinstance(self.project_url, Unset):
            project_url = UNSET
        else:
            project_url = self.project_url

        creator: int | None | Unset
        if isinstance(self.creator, Unset):
            creator = UNSET
        else:
            creator = self.creator

        creator_display: None | str | Unset
        if isinstance(self.creator_display, Unset):
            creator_display = UNSET
        else:
            creator_display = self.creator_display

        assigned_to: int | None | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        else:
            assigned_to = self.assigned_to

        assigned_to_display: None | str | Unset
        if isinstance(self.assigned_to_display, Unset):
            assigned_to_display = UNSET
        else:
            assigned_to_display = self.assigned_to_display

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

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        is_logged: bool | None | Unset
        if isinstance(self.is_logged, Unset):
            is_logged = UNSET
        else:
            is_logged = self.is_logged

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_assigned: None | str | Unset
        if isinstance(self.is_assigned, Unset):
            is_assigned = UNSET
        else:
            is_assigned = self.is_assigned

        is_completed: bool | None | Unset
        if isinstance(self.is_completed, Unset):
            is_completed = UNSET
        else:
            is_completed = self.is_completed

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        list_: int | None | Unset
        if isinstance(self.list_, Unset):
            list_ = UNSET
        else:
            list_ = self.list_

        list_display: None | str | Unset
        if isinstance(self.list_display, Unset):
            list_display = UNSET
        else:
            list_display = self.list_display

        priority: int | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority.value

        priority_display: None | str | Unset
        if isinstance(self.priority_display, Unset):
            priority_display = UNSET
        else:
            priority_display = self.priority_display

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        status_display: None | str | Unset
        if isinstance(self.status_display, Unset):
            status_display = UNSET
        else:
            status_display = self.status_display

        is_overdue: None | str | Unset
        if isinstance(self.is_overdue, Unset):
            is_overdue = UNSET
        else:
            is_overdue = self.is_overdue

        is_due_today: None | str | Unset
        if isinstance(self.is_due_today, Unset):
            is_due_today = UNSET
        else:
            is_due_today = self.is_due_today

        assigned_to_photo: None | str | Unset
        if isinstance(self.assigned_to_photo, Unset):
            assigned_to_photo = UNSET
        else:
            assigned_to_photo = self.assigned_to_photo

        estimate: float | None | Unset
        if isinstance(self.estimate, Unset):
            estimate = UNSET
        else:
            estimate = self.estimate

        labels: list[int | None] | None | Unset
        if isinstance(self.labels, Unset):
            labels = UNSET
        elif isinstance(self.labels, list):
            labels = []
            for labels_type_0_item_data in self.labels:
                labels_type_0_item: int | None
                labels_type_0_item = labels_type_0_item_data
                labels.append(labels_type_0_item)

        else:
            labels = self.labels

        labels_tags: None | str | Unset
        if isinstance(self.labels_tags, Unset):
            labels_tags = UNSET
        else:
            labels_tags = self.labels_tags

        is_private: bool | None | Unset
        if isinstance(self.is_private, Unset):
            is_private = UNSET
        else:
            is_private = self.is_private

        hours_actual: None | str | Unset
        if isinstance(self.hours_actual, Unset):
            hours_actual = UNSET
        else:
            hours_actual = self.hours_actual

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        annex: int | None | Unset
        if isinstance(self.annex, Unset):
            annex = UNSET
        else:
            annex = self.annex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pk is not UNSET:
            field_dict["pk"] = pk
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if project_url is not UNSET:
            field_dict["project_url"] = project_url
        if creator is not UNSET:
            field_dict["creator"] = creator
        if creator_display is not UNSET:
            field_dict["creator_display"] = creator_display
        if assigned_to is not UNSET:
            field_dict["assigned_to"] = assigned_to
        if assigned_to_display is not UNSET:
            field_dict["assigned_to_display"] = assigned_to_display
        if project is not UNSET:
            field_dict["project"] = project
        if project_display is not UNSET:
            field_dict["project_display"] = project_display
        if team is not UNSET:
            field_dict["team"] = team
        if title is not UNSET:
            field_dict["title"] = title
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if is_logged is not UNSET:
            field_dict["is_logged"] = is_logged
        if code is not UNSET:
            field_dict["code"] = code
        if due_date is not UNSET:
            field_dict["due_date"] = due_date
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if description is not UNSET:
            field_dict["description"] = description
        if is_assigned is not UNSET:
            field_dict["is_assigned"] = is_assigned
        if is_completed is not UNSET:
            field_dict["is_completed"] = is_completed
        if order is not UNSET:
            field_dict["order"] = order
        if list_ is not UNSET:
            field_dict["list"] = list_
        if list_display is not UNSET:
            field_dict["list_display"] = list_display
        if priority is not UNSET:
            field_dict["priority"] = priority
        if priority_display is not UNSET:
            field_dict["priority_display"] = priority_display
        if status is not UNSET:
            field_dict["status"] = status
        if status_display is not UNSET:
            field_dict["status_display"] = status_display
        if is_overdue is not UNSET:
            field_dict["is_overdue"] = is_overdue
        if is_due_today is not UNSET:
            field_dict["is_due_today"] = is_due_today
        if assigned_to_photo is not UNSET:
            field_dict["assigned_to_photo"] = assigned_to_photo
        if estimate is not UNSET:
            field_dict["estimate"] = estimate
        if labels is not UNSET:
            field_dict["labels"] = labels
        if labels_tags is not UNSET:
            field_dict["labels_tags"] = labels_tags
        if is_private is not UNSET:
            field_dict["is_private"] = is_private
        if hours_actual is not UNSET:
            field_dict["hours_actual"] = hours_actual
        if phase is not UNSET:
            field_dict["phase"] = phase
        if annex is not UNSET:
            field_dict["annex"] = annex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_url = _parse_absolute_url(d.pop("absolute_url", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_project_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_url = _parse_project_url(d.pop("project_url", UNSET))

        def _parse_creator(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        creator = _parse_creator(d.pop("creator", UNSET))

        def _parse_creator_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        creator_display = _parse_creator_display(d.pop("creator_display", UNSET))

        def _parse_assigned_to(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        assigned_to = _parse_assigned_to(d.pop("assigned_to", UNSET))

        def _parse_assigned_to_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_to_display = _parse_assigned_to_display(d.pop("assigned_to_display", UNSET))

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

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_is_archived(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_archived = _parse_is_archived(d.pop("is_archived", UNSET))

        def _parse_is_logged(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_logged = _parse_is_logged(d.pop("is_logged", UNSET))

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))

        def _parse_due_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)

                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_date = _parse_due_date(d.pop("due_date", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_is_assigned(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_assigned = _parse_is_assigned(d.pop("is_assigned", UNSET))

        def _parse_is_completed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_completed = _parse_is_completed(d.pop("is_completed", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_list_(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        list_ = _parse_list_(d.pop("list", UNSET))

        def _parse_list_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        list_display = _parse_list_display(d.pop("list_display", UNSET))

        _priority = d.pop("priority", UNSET)
        priority: TaskQuerysetOutputPriority | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = TaskQuerysetOutputPriority(_priority)

        def _parse_priority_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        priority_display = _parse_priority_display(d.pop("priority_display", UNSET))

        _status = d.pop("status", UNSET)
        status: TaskQuerysetOutputStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = TaskQuerysetOutputStatus(_status)

        def _parse_status_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_display = _parse_status_display(d.pop("status_display", UNSET))

        def _parse_is_overdue(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_overdue = _parse_is_overdue(d.pop("is_overdue", UNSET))

        def _parse_is_due_today(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_due_today = _parse_is_due_today(d.pop("is_due_today", UNSET))

        def _parse_assigned_to_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_to_photo = _parse_assigned_to_photo(d.pop("assigned_to_photo", UNSET))

        def _parse_estimate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        estimate = _parse_estimate(d.pop("estimate", UNSET))

        def _parse_labels(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                labels_type_0 = []
                _labels_type_0 = data
                for labels_type_0_item_data in _labels_type_0:

                    def _parse_labels_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    labels_type_0_item = _parse_labels_type_0_item(labels_type_0_item_data)

                    labels_type_0.append(labels_type_0_item)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        labels = _parse_labels(d.pop("labels", UNSET))

        def _parse_labels_tags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        labels_tags = _parse_labels_tags(d.pop("labels_tags", UNSET))

        def _parse_is_private(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_private = _parse_is_private(d.pop("is_private", UNSET))

        def _parse_hours_actual(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hours_actual = _parse_hours_actual(d.pop("hours_actual", UNSET))

        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_annex(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        annex = _parse_annex(d.pop("annex", UNSET))

        task_queryset_output = cls(
            pk=pk,
            absolute_url=absolute_url,
            api_url=api_url,
            project_url=project_url,
            creator=creator,
            creator_display=creator_display,
            assigned_to=assigned_to,
            assigned_to_display=assigned_to_display,
            project=project,
            project_display=project_display,
            team=team,
            title=title,
            is_archived=is_archived,
            is_logged=is_logged,
            code=code,
            due_date=due_date,
            completed_at=completed_at,
            description=description,
            is_assigned=is_assigned,
            is_completed=is_completed,
            order=order,
            list_=list_,
            list_display=list_display,
            priority=priority,
            priority_display=priority_display,
            status=status,
            status_display=status_display,
            is_overdue=is_overdue,
            is_due_today=is_due_today,
            assigned_to_photo=assigned_to_photo,
            estimate=estimate,
            labels=labels,
            labels_tags=labels_tags,
            is_private=is_private,
            hours_actual=hours_actual,
            phase=phase,
            annex=annex,
        )

        task_queryset_output.additional_properties = d
        return task_queryset_output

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
