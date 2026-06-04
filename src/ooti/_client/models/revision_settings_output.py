from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.revision_settings_output_public_index_source import (
    RevisionSettingsOutputPublicIndexSource,
)
from ..models.revision_settings_output_revision_method import RevisionSettingsOutputRevisionMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contractor import Contractor


T = TypeVar("T", bound="RevisionSettingsOutput")


@_attrs_define
class RevisionSettingsOutput:
    """
    Attributes:
        project (int | None | Unset):
        contractors (list[Contractor | None] | None | Unset):
        public_index_date (datetime.date | None | Unset):
        public_index_value (float | None | Unset):
        public_index_source (RevisionSettingsOutputPublicIndexSource | Unset): * `manual` - Manuel
            * `ing` - ING
        revision_factor1 (float | None | Unset):
        revision_factor2 (float | None | Unset):
        revision_precision (float | None | Unset):
        revision_round_up (bool | None | Unset):
        revision_method (RevisionSettingsOutputRevisionMethod | Unset): * `total` - Total
            * `deduct_subcontracts` - Déduire les sous-traitants
            * `total_without_sub` - Total sans révisions sous-traitantes
    """

    project: int | None | Unset = UNSET
    contractors: list[Contractor | None] | None | Unset = UNSET
    public_index_date: datetime.date | None | Unset = UNSET
    public_index_value: float | None | Unset = UNSET
    public_index_source: RevisionSettingsOutputPublicIndexSource | Unset = UNSET
    revision_factor1: float | None | Unset = UNSET
    revision_factor2: float | None | Unset = UNSET
    revision_precision: float | None | Unset = UNSET
    revision_round_up: bool | None | Unset = UNSET
    revision_method: RevisionSettingsOutputRevisionMethod | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.contractor import Contractor

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        contractors: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.contractors, Unset):
            contractors = UNSET
        elif isinstance(self.contractors, list):
            contractors = []
            for contractors_type_0_item_data in self.contractors:
                contractors_type_0_item: dict[str, Any] | None
                if isinstance(contractors_type_0_item_data, Contractor):
                    contractors_type_0_item = contractors_type_0_item_data.to_dict()
                else:
                    contractors_type_0_item = contractors_type_0_item_data
                contractors.append(contractors_type_0_item)

        else:
            contractors = self.contractors

        public_index_date: None | str | Unset
        if isinstance(self.public_index_date, Unset):
            public_index_date = UNSET
        elif isinstance(self.public_index_date, datetime.date):
            public_index_date = self.public_index_date.isoformat()
        else:
            public_index_date = self.public_index_date

        public_index_value: float | None | Unset
        if isinstance(self.public_index_value, Unset):
            public_index_value = UNSET
        else:
            public_index_value = self.public_index_value

        public_index_source: str | Unset = UNSET
        if not isinstance(self.public_index_source, Unset):
            public_index_source = self.public_index_source.value

        revision_factor1: float | None | Unset
        if isinstance(self.revision_factor1, Unset):
            revision_factor1 = UNSET
        else:
            revision_factor1 = self.revision_factor1

        revision_factor2: float | None | Unset
        if isinstance(self.revision_factor2, Unset):
            revision_factor2 = UNSET
        else:
            revision_factor2 = self.revision_factor2

        revision_precision: float | None | Unset
        if isinstance(self.revision_precision, Unset):
            revision_precision = UNSET
        else:
            revision_precision = self.revision_precision

        revision_round_up: bool | None | Unset
        if isinstance(self.revision_round_up, Unset):
            revision_round_up = UNSET
        else:
            revision_round_up = self.revision_round_up

        revision_method: str | Unset = UNSET
        if not isinstance(self.revision_method, Unset):
            revision_method = self.revision_method.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if project is not UNSET:
            field_dict["project"] = project
        if contractors is not UNSET:
            field_dict["contractors"] = contractors
        if public_index_date is not UNSET:
            field_dict["public_index_date"] = public_index_date
        if public_index_value is not UNSET:
            field_dict["public_index_value"] = public_index_value
        if public_index_source is not UNSET:
            field_dict["public_index_source"] = public_index_source
        if revision_factor1 is not UNSET:
            field_dict["revision_factor1"] = revision_factor1
        if revision_factor2 is not UNSET:
            field_dict["revision_factor2"] = revision_factor2
        if revision_precision is not UNSET:
            field_dict["revision_precision"] = revision_precision
        if revision_round_up is not UNSET:
            field_dict["revision_round_up"] = revision_round_up
        if revision_method is not UNSET:
            field_dict["revision_method"] = revision_method

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contractor import Contractor

        d = dict(src_dict)

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_contractors(data: object) -> list[Contractor | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contractors_type_0 = []
                _contractors_type_0 = data
                for contractors_type_0_item_data in _contractors_type_0:

                    def _parse_contractors_type_0_item(data: object) -> Contractor | None:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            contractors_type_0_item_type_1 = Contractor.from_dict(data)

                            return contractors_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(Contractor | None, data)

                    contractors_type_0_item = _parse_contractors_type_0_item(
                        contractors_type_0_item_data
                    )

                    contractors_type_0.append(contractors_type_0_item)

                return contractors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Contractor | None] | None | Unset, data)

        contractors = _parse_contractors(d.pop("contractors", UNSET))

        def _parse_public_index_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                public_index_date_type_0 = datetime.date.fromisoformat(data)

                return public_index_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        public_index_date = _parse_public_index_date(d.pop("public_index_date", UNSET))

        def _parse_public_index_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        public_index_value = _parse_public_index_value(d.pop("public_index_value", UNSET))

        _public_index_source = d.pop("public_index_source", UNSET)
        public_index_source: RevisionSettingsOutputPublicIndexSource | Unset
        if isinstance(_public_index_source, Unset):
            public_index_source = UNSET
        else:
            public_index_source = RevisionSettingsOutputPublicIndexSource(_public_index_source)

        def _parse_revision_factor1(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        revision_factor1 = _parse_revision_factor1(d.pop("revision_factor1", UNSET))

        def _parse_revision_factor2(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        revision_factor2 = _parse_revision_factor2(d.pop("revision_factor2", UNSET))

        def _parse_revision_precision(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        revision_precision = _parse_revision_precision(d.pop("revision_precision", UNSET))

        def _parse_revision_round_up(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        revision_round_up = _parse_revision_round_up(d.pop("revision_round_up", UNSET))

        _revision_method = d.pop("revision_method", UNSET)
        revision_method: RevisionSettingsOutputRevisionMethod | Unset
        if isinstance(_revision_method, Unset):
            revision_method = UNSET
        else:
            revision_method = RevisionSettingsOutputRevisionMethod(_revision_method)

        revision_settings_output = cls(
            project=project,
            contractors=contractors,
            public_index_date=public_index_date,
            public_index_value=public_index_value,
            public_index_source=public_index_source,
            revision_factor1=revision_factor1,
            revision_factor2=revision_factor2,
            revision_precision=revision_precision,
            revision_round_up=revision_round_up,
            revision_method=revision_method,
        )

        revision_settings_output.additional_properties = d
        return revision_settings_output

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
