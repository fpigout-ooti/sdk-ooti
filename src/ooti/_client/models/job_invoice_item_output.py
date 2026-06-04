from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tax_code_nested import TaxCodeNested


T = TypeVar("T", bound="JobInvoiceItemOutput")


@_attrs_define
class JobInvoiceItemOutput:
    """
    Attributes:
        id (int | None | Unset):
        api_url (None | str | Unset):
        invoice (int | None | Unset):
        invoice_display (None | str | Unset):
        invoice_detail (None | str | Unset):
        project (int | None | Unset):
        project_detail (None | str | Unset):
        phases (list[int | None] | None | Unset):
        phases_display (None | str | Unset):
        annexes (list[int | None] | None | Unset):
        annexes_display (None | str | Unset):
        tax (None | str | Unset):
        tax_rate (None | str | Unset):
        tax_codes (list[None | TaxCodeNested] | None | Unset):
        fees (None | str | Unset):
        billed (None | str | Unset):
        subtotal (None | str | Unset):
        subtotal_ref (None | str | Unset):
        subtotal_project (float | None | Unset):
        amount (None | str | Unset):
        description (None | str | Unset):
        contractor_photo (None | str | Unset):
        contractor_display (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    invoice: int | None | Unset = UNSET
    invoice_display: None | str | Unset = UNSET
    invoice_detail: None | str | Unset = UNSET
    project: int | None | Unset = UNSET
    project_detail: None | str | Unset = UNSET
    phases: list[int | None] | None | Unset = UNSET
    phases_display: None | str | Unset = UNSET
    annexes: list[int | None] | None | Unset = UNSET
    annexes_display: None | str | Unset = UNSET
    tax: None | str | Unset = UNSET
    tax_rate: None | str | Unset = UNSET
    tax_codes: list[None | TaxCodeNested] | None | Unset = UNSET
    fees: None | str | Unset = UNSET
    billed: None | str | Unset = UNSET
    subtotal: None | str | Unset = UNSET
    subtotal_ref: None | str | Unset = UNSET
    subtotal_project: float | None | Unset = UNSET
    amount: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    contractor_photo: None | str | Unset = UNSET
    contractor_display: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.tax_code_nested import TaxCodeNested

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

        invoice: int | None | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        else:
            invoice = self.invoice

        invoice_display: None | str | Unset
        if isinstance(self.invoice_display, Unset):
            invoice_display = UNSET
        else:
            invoice_display = self.invoice_display

        invoice_detail: None | str | Unset
        if isinstance(self.invoice_detail, Unset):
            invoice_detail = UNSET
        else:
            invoice_detail = self.invoice_detail

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        project_detail: None | str | Unset
        if isinstance(self.project_detail, Unset):
            project_detail = UNSET
        else:
            project_detail = self.project_detail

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

        phases_display: None | str | Unset
        if isinstance(self.phases_display, Unset):
            phases_display = UNSET
        else:
            phases_display = self.phases_display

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

        annexes_display: None | str | Unset
        if isinstance(self.annexes_display, Unset):
            annexes_display = UNSET
        else:
            annexes_display = self.annexes_display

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

        fees: None | str | Unset
        if isinstance(self.fees, Unset):
            fees = UNSET
        else:
            fees = self.fees

        billed: None | str | Unset
        if isinstance(self.billed, Unset):
            billed = UNSET
        else:
            billed = self.billed

        subtotal: None | str | Unset
        if isinstance(self.subtotal, Unset):
            subtotal = UNSET
        else:
            subtotal = self.subtotal

        subtotal_ref: None | str | Unset
        if isinstance(self.subtotal_ref, Unset):
            subtotal_ref = UNSET
        else:
            subtotal_ref = self.subtotal_ref

        subtotal_project: float | None | Unset
        if isinstance(self.subtotal_project, Unset):
            subtotal_project = UNSET
        else:
            subtotal_project = self.subtotal_project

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

        contractor_photo: None | str | Unset
        if isinstance(self.contractor_photo, Unset):
            contractor_photo = UNSET
        else:
            contractor_photo = self.contractor_photo

        contractor_display: None | str | Unset
        if isinstance(self.contractor_display, Unset):
            contractor_display = UNSET
        else:
            contractor_display = self.contractor_display

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if invoice_display is not UNSET:
            field_dict["invoice_display"] = invoice_display
        if invoice_detail is not UNSET:
            field_dict["invoice_detail"] = invoice_detail
        if project is not UNSET:
            field_dict["project"] = project
        if project_detail is not UNSET:
            field_dict["project_detail"] = project_detail
        if phases is not UNSET:
            field_dict["phases"] = phases
        if phases_display is not UNSET:
            field_dict["phases_display"] = phases_display
        if annexes is not UNSET:
            field_dict["annexes"] = annexes
        if annexes_display is not UNSET:
            field_dict["annexes_display"] = annexes_display
        if tax is not UNSET:
            field_dict["tax"] = tax
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if fees is not UNSET:
            field_dict["fees"] = fees
        if billed is not UNSET:
            field_dict["billed"] = billed
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if subtotal_ref is not UNSET:
            field_dict["subtotal_ref"] = subtotal_ref
        if subtotal_project is not UNSET:
            field_dict["subtotal_project"] = subtotal_project
        if amount is not UNSET:
            field_dict["amount"] = amount
        if description is not UNSET:
            field_dict["description"] = description
        if contractor_photo is not UNSET:
            field_dict["contractor_photo"] = contractor_photo
        if contractor_display is not UNSET:
            field_dict["contractor_display"] = contractor_display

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

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_invoice(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice = _parse_invoice(d.pop("invoice", UNSET))

        def _parse_invoice_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_display = _parse_invoice_display(d.pop("invoice_display", UNSET))

        def _parse_invoice_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_detail = _parse_invoice_detail(d.pop("invoice_detail", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_project_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_detail = _parse_project_detail(d.pop("project_detail", UNSET))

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

        def _parse_phases_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phases_display = _parse_phases_display(d.pop("phases_display", UNSET))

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

        def _parse_annexes_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        annexes_display = _parse_annexes_display(d.pop("annexes_display", UNSET))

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

        def _parse_fees(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fees = _parse_fees(d.pop("fees", UNSET))

        def _parse_billed(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billed = _parse_billed(d.pop("billed", UNSET))

        def _parse_subtotal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtotal = _parse_subtotal(d.pop("subtotal", UNSET))

        def _parse_subtotal_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtotal_ref = _parse_subtotal_ref(d.pop("subtotal_ref", UNSET))

        def _parse_subtotal_project(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        subtotal_project = _parse_subtotal_project(d.pop("subtotal_project", UNSET))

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

        def _parse_contractor_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contractor_photo = _parse_contractor_photo(d.pop("contractor_photo", UNSET))

        def _parse_contractor_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contractor_display = _parse_contractor_display(d.pop("contractor_display", UNSET))

        job_invoice_item_output = cls(
            id=id,
            api_url=api_url,
            invoice=invoice,
            invoice_display=invoice_display,
            invoice_detail=invoice_detail,
            project=project,
            project_detail=project_detail,
            phases=phases,
            phases_display=phases_display,
            annexes=annexes,
            annexes_display=annexes_display,
            tax=tax,
            tax_rate=tax_rate,
            tax_codes=tax_codes,
            fees=fees,
            billed=billed,
            subtotal=subtotal,
            subtotal_ref=subtotal_ref,
            subtotal_project=subtotal_project,
            amount=amount,
            description=description,
            contractor_photo=contractor_photo,
            contractor_display=contractor_display,
        )

        job_invoice_item_output.additional_properties = d
        return job_invoice_item_output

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
