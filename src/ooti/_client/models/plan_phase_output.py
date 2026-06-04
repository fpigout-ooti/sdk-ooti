from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plan_revision import PlanRevision


T = TypeVar("T", bound="PlanPhaseOutput")


@_attrs_define
class PlanPhaseOutput:
    """
    Attributes:
        id (int | None | Unset):
        is_active (bool | None | Unset):
        is_immediate (bool | None | Unset):
        project_phase (None | str | Unset):
        zone_phase (int | None | Unset):
        progress (float | None | Unset):
        name (None | str | Unset):
        display_name (None | str | Unset):
        has_deliverables (bool | None | Unset):
        api_url (None | str | Unset):
        revisions (list[None | PlanRevision] | None | Unset):
        latest_revision_date (None | str | Unset):
        latest_revision (None | PlanRevision | Unset):
    """

    id: int | None | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    is_immediate: bool | None | Unset = UNSET
    project_phase: None | str | Unset = UNSET
    zone_phase: int | None | Unset = UNSET
    progress: float | None | Unset = UNSET
    name: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    has_deliverables: bool | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    revisions: list[None | PlanRevision] | None | Unset = UNSET
    latest_revision_date: None | str | Unset = UNSET
    latest_revision: None | PlanRevision | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.plan_revision import PlanRevision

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

        project_phase: None | str | Unset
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

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        has_deliverables: bool | None | Unset
        if isinstance(self.has_deliverables, Unset):
            has_deliverables = UNSET
        else:
            has_deliverables = self.has_deliverables

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        revisions: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.revisions, Unset):
            revisions = UNSET
        elif isinstance(self.revisions, list):
            revisions = []
            for revisions_type_0_item_data in self.revisions:
                revisions_type_0_item: dict[str, Any] | None
                if isinstance(revisions_type_0_item_data, PlanRevision):
                    revisions_type_0_item = revisions_type_0_item_data.to_dict()
                else:
                    revisions_type_0_item = revisions_type_0_item_data
                revisions.append(revisions_type_0_item)

        else:
            revisions = self.revisions

        latest_revision_date: None | str | Unset
        if isinstance(self.latest_revision_date, Unset):
            latest_revision_date = UNSET
        else:
            latest_revision_date = self.latest_revision_date

        latest_revision: dict[str, Any] | None | Unset
        if isinstance(self.latest_revision, Unset):
            latest_revision = UNSET
        elif isinstance(self.latest_revision, PlanRevision):
            latest_revision = self.latest_revision.to_dict()
        else:
            latest_revision = self.latest_revision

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
        if name is not UNSET:
            field_dict["name"] = name
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if has_deliverables is not UNSET:
            field_dict["has_deliverables"] = has_deliverables
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if revisions is not UNSET:
            field_dict["revisions"] = revisions
        if latest_revision_date is not UNSET:
            field_dict["latest_revision_date"] = latest_revision_date
        if latest_revision is not UNSET:
            field_dict["latest_revision"] = latest_revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_revision import PlanRevision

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

        def _parse_project_phase(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_has_deliverables(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_deliverables = _parse_has_deliverables(d.pop("has_deliverables", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_revisions(data: object) -> list[None | PlanRevision] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                revisions_type_0 = []
                _revisions_type_0 = data
                for revisions_type_0_item_data in _revisions_type_0:

                    def _parse_revisions_type_0_item(data: object) -> None | PlanRevision:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            revisions_type_0_item_type_1 = PlanRevision.from_dict(data)

                            return revisions_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | PlanRevision, data)

                    revisions_type_0_item = _parse_revisions_type_0_item(revisions_type_0_item_data)

                    revisions_type_0.append(revisions_type_0_item)

                return revisions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | PlanRevision] | None | Unset, data)

        revisions = _parse_revisions(d.pop("revisions", UNSET))

        def _parse_latest_revision_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        latest_revision_date = _parse_latest_revision_date(d.pop("latest_revision_date", UNSET))

        def _parse_latest_revision(data: object) -> None | PlanRevision | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                latest_revision_type_1 = PlanRevision.from_dict(data)

                return latest_revision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlanRevision | Unset, data)

        latest_revision = _parse_latest_revision(d.pop("latest_revision", UNSET))

        plan_phase_output = cls(
            id=id,
            is_active=is_active,
            is_immediate=is_immediate,
            project_phase=project_phase,
            zone_phase=zone_phase,
            progress=progress,
            name=name,
            display_name=display_name,
            has_deliverables=has_deliverables,
            api_url=api_url,
            revisions=revisions,
            latest_revision_date=latest_revision_date,
            latest_revision=latest_revision,
        )

        plan_phase_output.additional_properties = d
        return plan_phase_output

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
