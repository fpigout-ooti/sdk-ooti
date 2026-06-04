from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contact import Contact
    from ..models.project import Project
    from ..models.project_client_output_client_detail_type_0 import (
        ProjectClientOutputClientDetailType0,
    )


T = TypeVar("T", bound="ProjectClientOutput")


@_attrs_define
class ProjectClientOutput:
    """
    Attributes:
        pk (int | None | Unset):
        id (int | None | Unset):
        display (None | str | Unset):
        api_url (None | str | Unset):
        project (int | None | Unset):
        project_detail (None | Project | Unset):
        client (int | None | Unset):
        client_detail (None | ProjectClientOutputClientDetailType0 | Unset):
        default_contact (int | None | Unset):
        default_contact_detail (Contact | None | Unset):
        contact_name (None | str | Unset): Return the project-specific contact name, or org-level default.
        contact_email (None | str | Unset): Return the project-specific contact email, or org-level default.
        contact_phone (None | str | Unset): Return the project-specific contact phone, or org-level default.
        is_default (bool | None | Unset):
        pct (float | None | Unset):
        balance (None | str | Unset):
        avg_days_to_get_paid (None | str | Unset):
        order (int | None | Unset):
        invoice_count (None | str | Unset):
        is_internal (None | str | Unset):
    """

    pk: int | None | Unset = UNSET
    id: int | None | Unset = UNSET
    display: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    project: int | None | Unset = UNSET
    project_detail: None | Project | Unset = UNSET
    client: int | None | Unset = UNSET
    client_detail: None | ProjectClientOutputClientDetailType0 | Unset = UNSET
    default_contact: int | None | Unset = UNSET
    default_contact_detail: Contact | None | Unset = UNSET
    contact_name: None | str | Unset = UNSET
    contact_email: None | str | Unset = UNSET
    contact_phone: None | str | Unset = UNSET
    is_default: bool | None | Unset = UNSET
    pct: float | None | Unset = UNSET
    balance: None | str | Unset = UNSET
    avg_days_to_get_paid: None | str | Unset = UNSET
    order: int | None | Unset = UNSET
    invoice_count: None | str | Unset = UNSET
    is_internal: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.contact import Contact
        from ..models.project import Project
        from ..models.project_client_output_client_detail_type_0 import (
            ProjectClientOutputClientDetailType0,
        )

        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        project_detail: dict[str, Any] | None | Unset
        if isinstance(self.project_detail, Unset):
            project_detail = UNSET
        elif isinstance(self.project_detail, Project):
            project_detail = self.project_detail.to_dict()
        else:
            project_detail = self.project_detail

        client: int | None | Unset
        if isinstance(self.client, Unset):
            client = UNSET
        else:
            client = self.client

        client_detail: dict[str, Any] | None | Unset
        if isinstance(self.client_detail, Unset):
            client_detail = UNSET
        elif isinstance(self.client_detail, ProjectClientOutputClientDetailType0):
            client_detail = self.client_detail.to_dict()
        else:
            client_detail = self.client_detail

        default_contact: int | None | Unset
        if isinstance(self.default_contact, Unset):
            default_contact = UNSET
        else:
            default_contact = self.default_contact

        default_contact_detail: dict[str, Any] | None | Unset
        if isinstance(self.default_contact_detail, Unset):
            default_contact_detail = UNSET
        elif isinstance(self.default_contact_detail, Contact):
            default_contact_detail = self.default_contact_detail.to_dict()
        else:
            default_contact_detail = self.default_contact_detail

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        contact_email: None | str | Unset
        if isinstance(self.contact_email, Unset):
            contact_email = UNSET
        else:
            contact_email = self.contact_email

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        is_default: bool | None | Unset
        if isinstance(self.is_default, Unset):
            is_default = UNSET
        else:
            is_default = self.is_default

        pct: float | None | Unset
        if isinstance(self.pct, Unset):
            pct = UNSET
        else:
            pct = self.pct

        balance: None | str | Unset
        if isinstance(self.balance, Unset):
            balance = UNSET
        else:
            balance = self.balance

        avg_days_to_get_paid: None | str | Unset
        if isinstance(self.avg_days_to_get_paid, Unset):
            avg_days_to_get_paid = UNSET
        else:
            avg_days_to_get_paid = self.avg_days_to_get_paid

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        invoice_count: None | str | Unset
        if isinstance(self.invoice_count, Unset):
            invoice_count = UNSET
        else:
            invoice_count = self.invoice_count

        is_internal: None | str | Unset
        if isinstance(self.is_internal, Unset):
            is_internal = UNSET
        else:
            is_internal = self.is_internal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pk is not UNSET:
            field_dict["pk"] = pk
        if id is not UNSET:
            field_dict["id"] = id
        if display is not UNSET:
            field_dict["display"] = display
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if project is not UNSET:
            field_dict["project"] = project
        if project_detail is not UNSET:
            field_dict["project_detail"] = project_detail
        if client is not UNSET:
            field_dict["client"] = client
        if client_detail is not UNSET:
            field_dict["client_detail"] = client_detail
        if default_contact is not UNSET:
            field_dict["default_contact"] = default_contact
        if default_contact_detail is not UNSET:
            field_dict["default_contact_detail"] = default_contact_detail
        if contact_name is not UNSET:
            field_dict["contact_name"] = contact_name
        if contact_email is not UNSET:
            field_dict["contact_email"] = contact_email
        if contact_phone is not UNSET:
            field_dict["contact_phone"] = contact_phone
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if pct is not UNSET:
            field_dict["pct"] = pct
        if balance is not UNSET:
            field_dict["balance"] = balance
        if avg_days_to_get_paid is not UNSET:
            field_dict["avg_days_to_get_paid"] = avg_days_to_get_paid
        if order is not UNSET:
            field_dict["order"] = order
        if invoice_count is not UNSET:
            field_dict["invoice_count"] = invoice_count
        if is_internal is not UNSET:
            field_dict["is_internal"] = is_internal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contact import Contact
        from ..models.project import Project
        from ..models.project_client_output_client_detail_type_0 import (
            ProjectClientOutputClientDetailType0,
        )

        d = dict(src_dict)

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_project_detail(data: object) -> None | Project | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                project_detail_type_1 = Project.from_dict(data)

                return project_detail_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Project | Unset, data)

        project_detail = _parse_project_detail(d.pop("project_detail", UNSET))

        def _parse_client(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client = _parse_client(d.pop("client", UNSET))

        def _parse_client_detail(
            data: object,
        ) -> None | ProjectClientOutputClientDetailType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                client_detail_type_0 = ProjectClientOutputClientDetailType0.from_dict(data)

                return client_detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProjectClientOutputClientDetailType0 | Unset, data)

        client_detail = _parse_client_detail(d.pop("client_detail", UNSET))

        def _parse_default_contact(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_contact = _parse_default_contact(d.pop("default_contact", UNSET))

        def _parse_default_contact_detail(data: object) -> Contact | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                default_contact_detail_type_1 = Contact.from_dict(data)

                return default_contact_detail_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Contact | None | Unset, data)

        default_contact_detail = _parse_default_contact_detail(
            d.pop("default_contact_detail", UNSET)
        )

        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contact_name", UNSET))

        def _parse_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_email = _parse_contact_email(d.pop("contact_email", UNSET))

        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contact_phone", UNSET))

        def _parse_is_default(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_default = _parse_is_default(d.pop("is_default", UNSET))

        def _parse_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pct = _parse_pct(d.pop("pct", UNSET))

        def _parse_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        balance = _parse_balance(d.pop("balance", UNSET))

        def _parse_avg_days_to_get_paid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avg_days_to_get_paid = _parse_avg_days_to_get_paid(d.pop("avg_days_to_get_paid", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_invoice_count(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_count = _parse_invoice_count(d.pop("invoice_count", UNSET))

        def _parse_is_internal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_internal = _parse_is_internal(d.pop("is_internal", UNSET))

        project_client_output = cls(
            pk=pk,
            id=id,
            display=display,
            api_url=api_url,
            project=project,
            project_detail=project_detail,
            client=client,
            client_detail=client_detail,
            default_contact=default_contact,
            default_contact_detail=default_contact_detail,
            contact_name=contact_name,
            contact_email=contact_email,
            contact_phone=contact_phone,
            is_default=is_default,
            pct=pct,
            balance=balance,
            avg_days_to_get_paid=avg_days_to_get_paid,
            order=order,
            invoice_count=invoice_count,
            is_internal=is_internal,
        )

        project_client_output.additional_properties = d
        return project_client_output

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
