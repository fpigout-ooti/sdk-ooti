from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invoice_item_input_type import InvoiceItemInputType
from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoiceItemInput")


@_attrs_define
class InvoiceItemInput:
    """
    Attributes:
        amount (float | None | Unset):
        description (None | str | Unset):
        invoice (int | None | Unset):
        order (int | None | Unset):
        subtitle (None | str | Unset):
        tax_code (int | None | Unset):
        tax_codes (list[int | None] | None | Unset):
        tax_rate (float | None | Unset):
        type_ (InvoiceItemInputType | Unset): * `1` - Production
            * `2` - Notes de Frais
            * `3` - Annexe
            * `5` - FF&E
            * `6` - Heures
            * `4` - Autre
            * `7` - Acompte
            * `8` - Insource
            * `9` - Avoir
            * `10` - Insourcing production
            * `11` - Insourcing Annex
            * `12` - Element de contrat
            * `13` - En-tête
            * `14` - Sous-total Default: InvoiceItemInputType.VALUE_4.
        is_billable (bool | None | Unset):
        is_hidden (bool | None | Unset):
        is_mockup (bool | None | Unset):
    """

    amount: float | None | Unset = UNSET
    description: None | str | Unset = UNSET
    invoice: int | None | Unset = UNSET
    order: int | None | Unset = UNSET
    subtitle: None | str | Unset = UNSET
    tax_code: int | None | Unset = UNSET
    tax_codes: list[int | None] | None | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    type_: InvoiceItemInputType | Unset = InvoiceItemInputType.VALUE_4
    is_billable: bool | None | Unset = UNSET
    is_hidden: bool | None | Unset = UNSET
    is_mockup: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        invoice: int | None | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        else:
            invoice = self.invoice

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        subtitle: None | str | Unset
        if isinstance(self.subtitle, Unset):
            subtitle = UNSET
        else:
            subtitle = self.subtitle

        tax_code: int | None | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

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

        tax_rate: float | None | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

        type_: int | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        is_billable: bool | None | Unset
        if isinstance(self.is_billable, Unset):
            is_billable = UNSET
        else:
            is_billable = self.is_billable

        is_hidden: bool | None | Unset
        if isinstance(self.is_hidden, Unset):
            is_hidden = UNSET
        else:
            is_hidden = self.is_hidden

        is_mockup: bool | None | Unset
        if isinstance(self.is_mockup, Unset):
            is_mockup = UNSET
        else:
            is_mockup = self.is_mockup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if description is not UNSET:
            field_dict["description"] = description
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if order is not UNSET:
            field_dict["order"] = order
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if type_ is not UNSET:
            field_dict["type"] = type_
        if is_billable is not UNSET:
            field_dict["is_billable"] = is_billable
        if is_hidden is not UNSET:
            field_dict["is_hidden"] = is_hidden
        if is_mockup is not UNSET:
            field_dict["is_mockup"] = is_mockup

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_invoice(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice = _parse_invoice(d.pop("invoice", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_subtitle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtitle = _parse_subtitle(d.pop("subtitle", UNSET))

        def _parse_tax_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tax_code = _parse_tax_code(d.pop("tax_code", UNSET))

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

        def _parse_tax_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("tax_rate", UNSET))

        _type_ = d.pop("type", UNSET)
        type_: InvoiceItemInputType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = InvoiceItemInputType(_type_)

        def _parse_is_billable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_billable = _parse_is_billable(d.pop("is_billable", UNSET))

        def _parse_is_hidden(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_hidden = _parse_is_hidden(d.pop("is_hidden", UNSET))

        def _parse_is_mockup(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_mockup = _parse_is_mockup(d.pop("is_mockup", UNSET))

        invoice_item_input = cls(
            amount=amount,
            description=description,
            invoice=invoice,
            order=order,
            subtitle=subtitle,
            tax_code=tax_code,
            tax_codes=tax_codes,
            tax_rate=tax_rate,
            type_=type_,
            is_billable=is_billable,
            is_hidden=is_hidden,
            is_mockup=is_mockup,
        )

        invoice_item_input.additional_properties = d
        return invoice_item_input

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
