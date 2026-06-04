from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.checklist_client import ChecklistClient
    from ..models.checklist_invoice import ChecklistInvoice
    from ..models.checklist_organization import ChecklistOrganization


T = TypeVar("T", bound="InvoiceChecklist")


@_attrs_define
class InvoiceChecklist:
    """
    Attributes:
        organization (ChecklistOrganization | None | Unset):
        client (ChecklistClient | None | Unset):
        invoice (ChecklistInvoice | None | Unset):
    """

    organization: ChecklistOrganization | None | Unset = UNSET
    client: ChecklistClient | None | Unset = UNSET
    invoice: ChecklistInvoice | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.checklist_client import ChecklistClient
        from ..models.checklist_invoice import ChecklistInvoice
        from ..models.checklist_organization import ChecklistOrganization

        organization: dict[str, Any] | None | Unset
        if isinstance(self.organization, Unset):
            organization = UNSET
        elif isinstance(self.organization, ChecklistOrganization):
            organization = self.organization.to_dict()
        else:
            organization = self.organization

        client: dict[str, Any] | None | Unset
        if isinstance(self.client, Unset):
            client = UNSET
        elif isinstance(self.client, ChecklistClient):
            client = self.client.to_dict()
        else:
            client = self.client

        invoice: dict[str, Any] | None | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        elif isinstance(self.invoice, ChecklistInvoice):
            invoice = self.invoice.to_dict()
        else:
            invoice = self.invoice

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if organization is not UNSET:
            field_dict["organization"] = organization
        if client is not UNSET:
            field_dict["client"] = client
        if invoice is not UNSET:
            field_dict["invoice"] = invoice

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.checklist_client import ChecklistClient
        from ..models.checklist_invoice import ChecklistInvoice
        from ..models.checklist_organization import ChecklistOrganization

        d = dict(src_dict)

        def _parse_organization(data: object) -> ChecklistOrganization | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                organization_type_1 = ChecklistOrganization.from_dict(data)

                return organization_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChecklistOrganization | None | Unset, data)

        organization = _parse_organization(d.pop("organization", UNSET))

        def _parse_client(data: object) -> ChecklistClient | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                client_type_1 = ChecklistClient.from_dict(data)

                return client_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChecklistClient | None | Unset, data)

        client = _parse_client(d.pop("client", UNSET))

        def _parse_invoice(data: object) -> ChecklistInvoice | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                invoice_type_1 = ChecklistInvoice.from_dict(data)

                return invoice_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChecklistInvoice | None | Unset, data)

        invoice = _parse_invoice(d.pop("invoice", UNSET))

        invoice_checklist = cls(
            organization=organization,
            client=client,
            invoice=invoice,
        )

        invoice_checklist.additional_properties = d
        return invoice_checklist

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
