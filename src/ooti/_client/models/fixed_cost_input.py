from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fixed_cost_input_type import FixedCostInputType
from ..types import UNSET, Unset

T = TypeVar("T", bound="FixedCostInput")


@_attrs_define
class FixedCostInput:
    """
    Attributes:
        amount_actual (None | str | Unset):
        amount_budgeted (None | str | Unset):
        description (None | str | Unset):
        type_ (FixedCostInputType | Unset): * `monthly` - Mensuel
            * `annual` - Annuel
        title (None | str | Unset):
        year (int | None | Unset):
        month (int | None | Unset):
        team (int | None | Unset):
        tax_rate (float | None | Unset):
        tax_codes (list[int | None] | None | Unset):
        group (int | None | Unset):
        order (int | None | Unset):
    """

    amount_actual: None | str | Unset = UNSET
    amount_budgeted: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    type_: FixedCostInputType | Unset = UNSET
    title: None | str | Unset = UNSET
    year: int | None | Unset = UNSET
    month: int | None | Unset = UNSET
    team: int | None | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    tax_codes: list[int | None] | None | Unset = UNSET
    group: int | None | Unset = UNSET
    order: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount_actual: None | str | Unset
        if isinstance(self.amount_actual, Unset):
            amount_actual = UNSET
        else:
            amount_actual = self.amount_actual

        amount_budgeted: None | str | Unset
        if isinstance(self.amount_budgeted, Unset):
            amount_budgeted = UNSET
        else:
            amount_budgeted = self.amount_budgeted

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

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

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        tax_rate: float | None | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

        tax_codes: list[int | None] | None | Unset
        if isinstance(self.tax_codes, Unset):
            tax_codes = UNSET
        elif isinstance(self.tax_codes, list):
            tax_codes = []
            for tax_codes_type_0_item_data in self.tax_codes:
                tax_codes_type_0_item: int | None
                tax_codes_type_0_item = tax_codes_type_0_item_data
                tax_codes.append(tax_codes_type_0_item)

        else:
            tax_codes = self.tax_codes

        group: int | None | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount_actual is not UNSET:
            field_dict["amount_actual"] = amount_actual
        if amount_budgeted is not UNSET:
            field_dict["amount_budgeted"] = amount_budgeted
        if description is not UNSET:
            field_dict["description"] = description
        if type_ is not UNSET:
            field_dict["type"] = type_
        if title is not UNSET:
            field_dict["title"] = title
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month
        if team is not UNSET:
            field_dict["team"] = team
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if group is not UNSET:
            field_dict["group"] = group
        if order is not UNSET:
            field_dict["order"] = order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_amount_actual(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_actual = _parse_amount_actual(d.pop("amount_actual", UNSET))

        def _parse_amount_budgeted(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_budgeted = _parse_amount_budgeted(d.pop("amount_budgeted", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _type_ = d.pop("type", UNSET)
        type_: FixedCostInputType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = FixedCostInputType(_type_)

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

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

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_tax_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("tax_rate", UNSET))

        def _parse_tax_codes(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tax_codes_type_0 = []
                _tax_codes_type_0 = data
                for tax_codes_type_0_item_data in _tax_codes_type_0:

                    def _parse_tax_codes_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    tax_codes_type_0_item = _parse_tax_codes_type_0_item(tax_codes_type_0_item_data)

                    tax_codes_type_0.append(tax_codes_type_0_item)

                return tax_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        tax_codes = _parse_tax_codes(d.pop("tax_codes", UNSET))

        def _parse_group(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group = _parse_group(d.pop("group", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        fixed_cost_input = cls(
            amount_actual=amount_actual,
            amount_budgeted=amount_budgeted,
            description=description,
            type_=type_,
            title=title,
            year=year,
            month=month,
            team=team,
            tax_rate=tax_rate,
            tax_codes=tax_codes,
            group=group,
            order=order,
        )

        fixed_cost_input.additional_properties = d
        return fixed_cost_input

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
