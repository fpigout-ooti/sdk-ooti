from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fixed_cost_output_type import FixedCostOutputType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tax_code import TaxCode


T = TypeVar("T", bound="FixedCostOutput")


@_attrs_define
class FixedCostOutput:
    """
    Attributes:
        amount_actual (None | str | Unset):
        amount_budgeted (None | str | Unset):
        api_url (None | str | Unset):
        set_annual_budget_url (None | str | Unset):
        description (None | str | Unset):
        id (int | None | Unset):
        type_ (FixedCostOutputType | Unset): * `monthly` - Mensuel
            * `annual` - Annuel
        title (None | str | Unset):
        type_display (None | str | Unset):
        tax_codes (list[None | TaxCode] | None | Unset):
        year (int | None | Unset):
        month (int | None | Unset):
        team (int | None | Unset):
        team_display (None | str | Unset):
        team_detail (None | str | Unset):
        months (None | str | Unset):
        tax_rate (float | None | Unset):
        group (int | None | Unset):
        group_display (None | str | Unset):
        order (int | None | Unset):
    """

    amount_actual: None | str | Unset = UNSET
    amount_budgeted: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    set_annual_budget_url: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    id: int | None | Unset = UNSET
    type_: FixedCostOutputType | Unset = UNSET
    title: None | str | Unset = UNSET
    type_display: None | str | Unset = UNSET
    tax_codes: list[None | TaxCode] | None | Unset = UNSET
    year: int | None | Unset = UNSET
    month: int | None | Unset = UNSET
    team: int | None | Unset = UNSET
    team_display: None | str | Unset = UNSET
    team_detail: None | str | Unset = UNSET
    months: None | str | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    group: int | None | Unset = UNSET
    group_display: None | str | Unset = UNSET
    order: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.tax_code import TaxCode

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

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        set_annual_budget_url: None | str | Unset
        if isinstance(self.set_annual_budget_url, Unset):
            set_annual_budget_url = UNSET
        else:
            set_annual_budget_url = self.set_annual_budget_url

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        type_display: None | str | Unset
        if isinstance(self.type_display, Unset):
            type_display = UNSET
        else:
            type_display = self.type_display

        tax_codes: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.tax_codes, Unset):
            tax_codes = UNSET
        elif isinstance(self.tax_codes, list):
            tax_codes = []
            for tax_codes_type_0_item_data in self.tax_codes:
                tax_codes_type_0_item: dict[str, Any] | None
                if isinstance(tax_codes_type_0_item_data, TaxCode):
                    tax_codes_type_0_item = tax_codes_type_0_item_data.to_dict()
                else:
                    tax_codes_type_0_item = tax_codes_type_0_item_data
                tax_codes.append(tax_codes_type_0_item)

        else:
            tax_codes = self.tax_codes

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

        team_display: None | str | Unset
        if isinstance(self.team_display, Unset):
            team_display = UNSET
        else:
            team_display = self.team_display

        team_detail: None | str | Unset
        if isinstance(self.team_detail, Unset):
            team_detail = UNSET
        else:
            team_detail = self.team_detail

        months: None | str | Unset
        if isinstance(self.months, Unset):
            months = UNSET
        else:
            months = self.months

        tax_rate: float | None | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

        group: int | None | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        group_display: None | str | Unset
        if isinstance(self.group_display, Unset):
            group_display = UNSET
        else:
            group_display = self.group_display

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
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if set_annual_budget_url is not UNSET:
            field_dict["set_annual_budget_url"] = set_annual_budget_url
        if description is not UNSET:
            field_dict["description"] = description
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if title is not UNSET:
            field_dict["title"] = title
        if type_display is not UNSET:
            field_dict["type_display"] = type_display
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month
        if team is not UNSET:
            field_dict["team"] = team
        if team_display is not UNSET:
            field_dict["team_display"] = team_display
        if team_detail is not UNSET:
            field_dict["team_detail"] = team_detail
        if months is not UNSET:
            field_dict["months"] = months
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if group is not UNSET:
            field_dict["group"] = group
        if group_display is not UNSET:
            field_dict["group_display"] = group_display
        if order is not UNSET:
            field_dict["order"] = order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tax_code import TaxCode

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

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_set_annual_budget_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        set_annual_budget_url = _parse_set_annual_budget_url(d.pop("set_annual_budget_url", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        _type_ = d.pop("type", UNSET)
        type_: FixedCostOutputType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = FixedCostOutputType(_type_)

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_type_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display = _parse_type_display(d.pop("type_display", UNSET))

        def _parse_tax_codes(data: object) -> list[None | TaxCode] | None | Unset:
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

                    def _parse_tax_codes_type_0_item(data: object) -> None | TaxCode:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            tax_codes_type_0_item_type_1 = TaxCode.from_dict(data)

                            return tax_codes_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | TaxCode, data)

                    tax_codes_type_0_item = _parse_tax_codes_type_0_item(tax_codes_type_0_item_data)

                    tax_codes_type_0.append(tax_codes_type_0_item)

                return tax_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | TaxCode] | None | Unset, data)

        tax_codes = _parse_tax_codes(d.pop("tax_codes", UNSET))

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

        def _parse_team_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_display = _parse_team_display(d.pop("team_display", UNSET))

        def _parse_team_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_detail = _parse_team_detail(d.pop("team_detail", UNSET))

        def _parse_months(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        months = _parse_months(d.pop("months", UNSET))

        def _parse_tax_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("tax_rate", UNSET))

        def _parse_group(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group = _parse_group(d.pop("group", UNSET))

        def _parse_group_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group_display = _parse_group_display(d.pop("group_display", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        fixed_cost_output = cls(
            amount_actual=amount_actual,
            amount_budgeted=amount_budgeted,
            api_url=api_url,
            set_annual_budget_url=set_annual_budget_url,
            description=description,
            id=id,
            type_=type_,
            title=title,
            type_display=type_display,
            tax_codes=tax_codes,
            year=year,
            month=month,
            team=team,
            team_display=team_display,
            team_detail=team_detail,
            months=months,
            tax_rate=tax_rate,
            group=group,
            group_display=group_display,
            order=order,
        )

        fixed_cost_output.additional_properties = d
        return fixed_cost_output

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
