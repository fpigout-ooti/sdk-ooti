from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedJobInvoiceItemInputRequest")


@_attrs_define
class PatchedJobInvoiceItemInputRequest:
    """
    Attributes:
        invoice (int | None | Unset):
        project (int | None | Unset):
        phases (list[int | None] | None | Unset):
        annexes (list[int | None] | None | Unset):
        tax (None | str | Unset):
        tax_rate (None | str | Unset):
        subtotal (None | str | Unset):
        amount (None | str | Unset):
        description (None | str | Unset):
        tax_codes (list[int | None] | None | Unset):
    """

    invoice: int | None | Unset = UNSET
    project: int | None | Unset = UNSET
    phases: list[int | None] | None | Unset = UNSET
    annexes: list[int | None] | None | Unset = UNSET
    tax: None | str | Unset = UNSET
    tax_rate: None | str | Unset = UNSET
    subtotal: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    tax_codes: list[int | None] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice: int | None | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        else:
            invoice = self.invoice

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        phases: list[int | None] | None | Unset
        if isinstance(self.phases, Unset):
            phases = UNSET
        elif isinstance(self.phases, list):
            phases = []
            for phases_type_0_item_data in self.phases:
                phases_type_0_item: int | None
                phases_type_0_item = phases_type_0_item_data
                phases.append(phases_type_0_item)

        else:
            phases = self.phases

        annexes: list[int | None] | None | Unset
        if isinstance(self.annexes, Unset):
            annexes = UNSET
        elif isinstance(self.annexes, list):
            annexes = []
            for annexes_type_0_item_data in self.annexes:
                annexes_type_0_item: int | None
                annexes_type_0_item = annexes_type_0_item_data
                annexes.append(annexes_type_0_item)

        else:
            annexes = self.annexes

        tax: None | str | Unset
        if isinstance(self.tax, Unset):
            tax = UNSET
        else:
            tax = self.tax

        tax_rate: None | str | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

        subtotal: None | str | Unset
        if isinstance(self.subtotal, Unset):
            subtotal = UNSET
        else:
            subtotal = self.subtotal

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if project is not UNSET:
            field_dict["project"] = project
        if phases is not UNSET:
            field_dict["phases"] = phases
        if annexes is not UNSET:
            field_dict["annexes"] = annexes
        if tax is not UNSET:
            field_dict["tax"] = tax
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if amount is not UNSET:
            field_dict["amount"] = amount
        if description is not UNSET:
            field_dict["description"] = description
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_invoice(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice = _parse_invoice(d.pop("invoice", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_phases(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                phases_type_0 = []
                _phases_type_0 = data
                for phases_type_0_item_data in _phases_type_0:

                    def _parse_phases_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    phases_type_0_item = _parse_phases_type_0_item(phases_type_0_item_data)

                    phases_type_0.append(phases_type_0_item)

                return phases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        phases = _parse_phases(d.pop("phases", UNSET))

        def _parse_annexes(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                annexes_type_0 = []
                _annexes_type_0 = data
                for annexes_type_0_item_data in _annexes_type_0:

                    def _parse_annexes_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    annexes_type_0_item = _parse_annexes_type_0_item(annexes_type_0_item_data)

                    annexes_type_0.append(annexes_type_0_item)

                return annexes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        annexes = _parse_annexes(d.pop("annexes", UNSET))

        def _parse_tax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax = _parse_tax(d.pop("tax", UNSET))

        def _parse_tax_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("tax_rate", UNSET))

        def _parse_subtotal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtotal = _parse_subtotal(d.pop("subtotal", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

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

        patched_job_invoice_item_input_request = cls(
            invoice=invoice,
            project=project,
            phases=phases,
            annexes=annexes,
            tax=tax,
            tax_rate=tax_rate,
            subtotal=subtotal,
            amount=amount,
            description=description,
            tax_codes=tax_codes,
        )

        patched_job_invoice_item_input_request.additional_properties = d
        return patched_job_invoice_item_input_request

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
