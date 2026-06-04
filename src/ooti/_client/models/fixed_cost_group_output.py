from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FixedCostGroupOutput")


@_attrs_define
class FixedCostGroupOutput:
    """
    Attributes:
        id (int | None | Unset):
        team (int | None | Unset):
        name (None | str | Unset):
        fixed_costs (list[int | None] | None | Unset):
        order (int | None | Unset):
        year (int | None | Unset):
    """

    id: int | None | Unset = UNSET
    team: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    fixed_costs: list[int | None] | None | Unset = UNSET
    order: int | None | Unset = UNSET
    year: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        fixed_costs: list[int | None] | None | Unset
        if isinstance(self.fixed_costs, Unset):
            fixed_costs = UNSET
        elif isinstance(self.fixed_costs, list):
            fixed_costs = []
            for fixed_costs_type_0_item_data in self.fixed_costs:
                fixed_costs_type_0_item: int | None
                fixed_costs_type_0_item = fixed_costs_type_0_item_data
                fixed_costs.append(fixed_costs_type_0_item)

        else:
            fixed_costs = self.fixed_costs

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        year: int | None | Unset
        if isinstance(self.year, Unset):
            year = UNSET
        else:
            year = self.year

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if team is not UNSET:
            field_dict["team"] = team
        if name is not UNSET:
            field_dict["name"] = name
        if fixed_costs is not UNSET:
            field_dict["fixed_costs"] = fixed_costs
        if order is not UNSET:
            field_dict["order"] = order
        if year is not UNSET:
            field_dict["year"] = year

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

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_fixed_costs(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fixed_costs_type_0 = []
                _fixed_costs_type_0 = data
                for fixed_costs_type_0_item_data in _fixed_costs_type_0:

                    def _parse_fixed_costs_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    fixed_costs_type_0_item = _parse_fixed_costs_type_0_item(
                        fixed_costs_type_0_item_data
                    )

                    fixed_costs_type_0.append(fixed_costs_type_0_item)

                return fixed_costs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        fixed_costs = _parse_fixed_costs(d.pop("fixed_costs", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_year(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        year = _parse_year(d.pop("year", UNSET))

        fixed_cost_group_output = cls(
            id=id,
            team=team,
            name=name,
            fixed_costs=fixed_costs,
            order=order,
            year=year,
        )

        fixed_cost_group_output.additional_properties = d
        return fixed_cost_group_output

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
