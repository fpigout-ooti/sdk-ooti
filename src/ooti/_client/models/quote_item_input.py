from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.quote_item_input_type import QuoteItemInputType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tax_code_nested import TaxCodeNested


T = TypeVar("T", bound="QuoteItemInput")


@_attrs_define
class QuoteItemInput:
    """Write serializer for QuoteItem.

    Resolves deliverable content types via Django's ContentType framework
    instead of importing cross-app model classes directly.

        Attributes:
            id (int | None | Unset):
            quote (int | None | Unset):
            type_ (QuoteItemInputType | Unset): * `1` - PhaseItem
                * `2` - AnnexItem
                * `3` - ContractItem
                * `4` - OtherItem
                * `5` - En-tête
                * `6` - Sous-total
            description (None | str | Unset):
            subtitle (None | str | Unset):
            amount (float | None | Unset): Return the computed amount for this quote item.
            deliverable_id (int | None | Unset):
            project_role (int | None | Unset):
            is_hours_item (bool | None | Unset):
            rate (float | None | Unset): Compute the hourly billing rate for this item's role assignment.

                Mirrors the rate resolution logic from the roles app:
                1. Look for a role rate matching the project and current date.
                2. Fall back to the project-role's ``billable_per_hour``.
                3. Fall back to any date-matching role rate (ignoring project).
                4. Fall back to the role's default ``billable_per_hour``.
            hours (float | None | Unset):
            tax_codes (list[None | TaxCodeNested] | None | Unset):
    """

    id: int | None | Unset = UNSET
    quote: int | None | Unset = UNSET
    type_: QuoteItemInputType | Unset = UNSET
    description: None | str | Unset = UNSET
    subtitle: None | str | Unset = UNSET
    amount: float | None | Unset = UNSET
    deliverable_id: int | None | Unset = UNSET
    project_role: int | None | Unset = UNSET
    is_hours_item: bool | None | Unset = UNSET
    rate: float | None | Unset = UNSET
    hours: float | None | Unset = UNSET
    tax_codes: list[None | TaxCodeNested] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.tax_code_nested import TaxCodeNested

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        quote: int | None | Unset
        if isinstance(self.quote, Unset):
            quote = UNSET
        else:
            quote = self.quote

        type_: int | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        subtitle: None | str | Unset
        if isinstance(self.subtitle, Unset):
            subtitle = UNSET
        else:
            subtitle = self.subtitle

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        deliverable_id: int | None | Unset
        if isinstance(self.deliverable_id, Unset):
            deliverable_id = UNSET
        else:
            deliverable_id = self.deliverable_id

        project_role: int | None | Unset
        if isinstance(self.project_role, Unset):
            project_role = UNSET
        else:
            project_role = self.project_role

        is_hours_item: bool | None | Unset
        if isinstance(self.is_hours_item, Unset):
            is_hours_item = UNSET
        else:
            is_hours_item = self.is_hours_item

        rate: float | None | Unset
        if isinstance(self.rate, Unset):
            rate = UNSET
        else:
            rate = self.rate

        hours: float | None | Unset
        if isinstance(self.hours, Unset):
            hours = UNSET
        else:
            hours = self.hours

        tax_codes: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.tax_codes, Unset):
            tax_codes = UNSET
        elif isinstance(self.tax_codes, list):
            tax_codes = []
            for tax_codes_type_0_item_data in self.tax_codes:
                tax_codes_type_0_item: dict[str, Any] | None
                if isinstance(tax_codes_type_0_item_data, TaxCodeNested):
                    tax_codes_type_0_item = tax_codes_type_0_item_data.to_dict()
                else:
                    tax_codes_type_0_item = tax_codes_type_0_item_data
                tax_codes.append(tax_codes_type_0_item)

        else:
            tax_codes = self.tax_codes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if quote is not UNSET:
            field_dict["quote"] = quote
        if type_ is not UNSET:
            field_dict["type"] = type_
        if description is not UNSET:
            field_dict["description"] = description
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if amount is not UNSET:
            field_dict["amount"] = amount
        if deliverable_id is not UNSET:
            field_dict["deliverable_id"] = deliverable_id
        if project_role is not UNSET:
            field_dict["project_role"] = project_role
        if is_hours_item is not UNSET:
            field_dict["is_hours_item"] = is_hours_item
        if rate is not UNSET:
            field_dict["rate"] = rate
        if hours is not UNSET:
            field_dict["hours"] = hours
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tax_code_nested import TaxCodeNested

        d = dict(src_dict)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_quote(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        quote = _parse_quote(d.pop("quote", UNSET))

        _type_ = d.pop("type", UNSET)
        type_: QuoteItemInputType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = QuoteItemInputType(_type_)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_subtitle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtitle = _parse_subtitle(d.pop("subtitle", UNSET))

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_deliverable_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        deliverable_id = _parse_deliverable_id(d.pop("deliverable_id", UNSET))

        def _parse_project_role(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project_role = _parse_project_role(d.pop("project_role", UNSET))

        def _parse_is_hours_item(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_hours_item = _parse_is_hours_item(d.pop("is_hours_item", UNSET))

        def _parse_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rate = _parse_rate(d.pop("rate", UNSET))

        def _parse_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hours = _parse_hours(d.pop("hours", UNSET))

        def _parse_tax_codes(data: object) -> list[None | TaxCodeNested] | None | Unset:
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

                    def _parse_tax_codes_type_0_item(data: object) -> None | TaxCodeNested:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            tax_codes_type_0_item_type_1 = TaxCodeNested.from_dict(data)

                            return tax_codes_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | TaxCodeNested, data)

                    tax_codes_type_0_item = _parse_tax_codes_type_0_item(tax_codes_type_0_item_data)

                    tax_codes_type_0.append(tax_codes_type_0_item)

                return tax_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | TaxCodeNested] | None | Unset, data)

        tax_codes = _parse_tax_codes(d.pop("tax_codes", UNSET))

        quote_item_input = cls(
            id=id,
            quote=quote,
            type_=type_,
            description=description,
            subtitle=subtitle,
            amount=amount,
            deliverable_id=deliverable_id,
            project_role=project_role,
            is_hours_item=is_hours_item,
            rate=rate,
            hours=hours,
            tax_codes=tax_codes,
        )

        quote_item_input.additional_properties = d
        return quote_item_input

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
