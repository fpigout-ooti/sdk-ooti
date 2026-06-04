from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FixedCostMonthOutput")


@_attrs_define
class FixedCostMonthOutput:
    """
    Attributes:
        id (int | None | Unset):
        api_url (None | str | Unset):
        fixed_cost (int | None | Unset):
        fixed_cost_detail (None | str | Unset):
        team (int | None | Unset):
        amount_budgeted (float | None | Unset):
        amount_budgeted_ttc (None | str | Unset):
        amount_actual (float | None | Unset):
        amount_actual_ttc (None | str | Unset):
        year (int | None | Unset):
        month (int | None | Unset):
        title (None | str | Unset):
        description (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    fixed_cost: int | None | Unset = UNSET
    fixed_cost_detail: None | str | Unset = UNSET
    team: int | None | Unset = UNSET
    amount_budgeted: float | None | Unset = UNSET
    amount_budgeted_ttc: None | str | Unset = UNSET
    amount_actual: float | None | Unset = UNSET
    amount_actual_ttc: None | str | Unset = UNSET
    year: int | None | Unset = UNSET
    month: int | None | Unset = UNSET
    title: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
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

        fixed_cost: int | None | Unset
        if isinstance(self.fixed_cost, Unset):
            fixed_cost = UNSET
        else:
            fixed_cost = self.fixed_cost

        fixed_cost_detail: None | str | Unset
        if isinstance(self.fixed_cost_detail, Unset):
            fixed_cost_detail = UNSET
        else:
            fixed_cost_detail = self.fixed_cost_detail

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        amount_budgeted: float | None | Unset
        if isinstance(self.amount_budgeted, Unset):
            amount_budgeted = UNSET
        else:
            amount_budgeted = self.amount_budgeted

        amount_budgeted_ttc: None | str | Unset
        if isinstance(self.amount_budgeted_ttc, Unset):
            amount_budgeted_ttc = UNSET
        else:
            amount_budgeted_ttc = self.amount_budgeted_ttc

        amount_actual: float | None | Unset
        if isinstance(self.amount_actual, Unset):
            amount_actual = UNSET
        else:
            amount_actual = self.amount_actual

        amount_actual_ttc: None | str | Unset
        if isinstance(self.amount_actual_ttc, Unset):
            amount_actual_ttc = UNSET
        else:
            amount_actual_ttc = self.amount_actual_ttc

        year: int | None | Unset
        if isinstance(self.year, Unset):
            year = UNSET
        else:
            year = self.year

        month: int | None | Unset
        if isinstance(self.month, Unset):
            month = UNSET
        else:
            month = self.month

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if fixed_cost is not UNSET:
            field_dict["fixed_cost"] = fixed_cost
        if fixed_cost_detail is not UNSET:
            field_dict["fixed_cost_detail"] = fixed_cost_detail
        if team is not UNSET:
            field_dict["team"] = team
        if amount_budgeted is not UNSET:
            field_dict["amount_budgeted"] = amount_budgeted
        if amount_budgeted_ttc is not UNSET:
            field_dict["amount_budgeted_ttc"] = amount_budgeted_ttc
        if amount_actual is not UNSET:
            field_dict["amount_actual"] = amount_actual
        if amount_actual_ttc is not UNSET:
            field_dict["amount_actual_ttc"] = amount_actual_ttc
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description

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

        def _parse_fixed_cost(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fixed_cost = _parse_fixed_cost(d.pop("fixed_cost", UNSET))

        def _parse_fixed_cost_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fixed_cost_detail = _parse_fixed_cost_detail(d.pop("fixed_cost_detail", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_amount_budgeted(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount_budgeted = _parse_amount_budgeted(d.pop("amount_budgeted", UNSET))

        def _parse_amount_budgeted_ttc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_budgeted_ttc = _parse_amount_budgeted_ttc(d.pop("amount_budgeted_ttc", UNSET))

        def _parse_amount_actual(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount_actual = _parse_amount_actual(d.pop("amount_actual", UNSET))

        def _parse_amount_actual_ttc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_actual_ttc = _parse_amount_actual_ttc(d.pop("amount_actual_ttc", UNSET))

        def _parse_year(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        year = _parse_year(d.pop("year", UNSET))

        def _parse_month(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        month = _parse_month(d.pop("month", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        fixed_cost_month_output = cls(
            id=id,
            api_url=api_url,
            fixed_cost=fixed_cost,
            fixed_cost_detail=fixed_cost_detail,
            team=team,
            amount_budgeted=amount_budgeted,
            amount_budgeted_ttc=amount_budgeted_ttc,
            amount_actual=amount_actual,
            amount_actual_ttc=amount_actual_ttc,
            year=year,
            month=month,
            title=title,
            description=description,
        )

        fixed_cost_month_output.additional_properties = d
        return fixed_cost_month_output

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
