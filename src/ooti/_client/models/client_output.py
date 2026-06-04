from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contact import Contact
    from ..models.currency import Currency
    from ..models.tag import Tag


T = TypeVar("T", bound="ClientOutput")


@_attrs_define
class ClientOutput:
    """
    Attributes:
        pk (int | None | Unset):
        id (int | None | Unset):
        is_internal (bool | None | Unset):
        api_url (None | str | Unset):
        currency (int | None | Unset):
        currency_detail (Currency | None | Unset):
        group (int | None | Unset):
        group_display (None | str | Unset):
        display (None | str | Unset):
        currency_display (None | str | Unset):
        number (None | str | Unset):
        account_number (None | str | Unset):
        phone (None | str | Unset):
        name (None | str | Unset):
        company_name (None | str | Unset):
        default_contact (int | None | Unset):
        default_contact_detail (Contact | None | Unset):
        contact_name (None | str | Unset): Primary contact name from default_contact, or client name as fallback.
        contact_email (None | str | Unset): Primary contact email from default_contact, or client email as fallback.
        contact_phone (None | str | Unset): Primary contact phone from default_contact, or client phone as fallback.
        email (None | str | Unset):
        address (None | str | Unset):
        billing_address (None | str | Unset):
        notes (None | str | Unset):
        balance (None | str | Unset):
        project_count (None | str | Unset):
        tags (list[int | None] | None | Unset):
        avg_days_to_get_paid (None | str | Unset):
        business_vat_id (None | str | Unset):
        siren (None | str | Unset):
        siret (None | str | Unset):
        rcs (None | str | Unset):
        sage_id (None | str | Unset):
        quickbooks_id (None | str | Unset):
        delivery_address (None | str | Unset):
        city (None | str | Unset):
        postal_code (None | str | Unset):
        country (None | str | Unset):
        tags_details (list[None | Tag] | None | Unset):
    """

    pk: int | None | Unset = UNSET
    id: int | None | Unset = UNSET
    is_internal: bool | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    currency: int | None | Unset = UNSET
    currency_detail: Currency | None | Unset = UNSET
    group: int | None | Unset = UNSET
    group_display: None | str | Unset = UNSET
    display: None | str | Unset = UNSET
    currency_display: None | str | Unset = UNSET
    number: None | str | Unset = UNSET
    account_number: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    company_name: None | str | Unset = UNSET
    default_contact: int | None | Unset = UNSET
    default_contact_detail: Contact | None | Unset = UNSET
    contact_name: None | str | Unset = UNSET
    contact_email: None | str | Unset = UNSET
    contact_phone: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    billing_address: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    balance: None | str | Unset = UNSET
    project_count: None | str | Unset = UNSET
    tags: list[int | None] | None | Unset = UNSET
    avg_days_to_get_paid: None | str | Unset = UNSET
    business_vat_id: None | str | Unset = UNSET
    siren: None | str | Unset = UNSET
    siret: None | str | Unset = UNSET
    rcs: None | str | Unset = UNSET
    sage_id: None | str | Unset = UNSET
    quickbooks_id: None | str | Unset = UNSET
    delivery_address: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    postal_code: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    tags_details: list[None | Tag] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.contact import Contact
        from ..models.currency import Currency
        from ..models.tag import Tag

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

        is_internal: bool | None | Unset
        if isinstance(self.is_internal, Unset):
            is_internal = UNSET
        else:
            is_internal = self.is_internal

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        currency: int | None | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        currency_detail: dict[str, Any] | None | Unset
        if isinstance(self.currency_detail, Unset):
            currency_detail = UNSET
        elif isinstance(self.currency_detail, Currency):
            currency_detail = self.currency_detail.to_dict()
        else:
            currency_detail = self.currency_detail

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

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        currency_display: None | str | Unset
        if isinstance(self.currency_display, Unset):
            currency_display = UNSET
        else:
            currency_display = self.currency_display

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        account_number: None | str | Unset
        if isinstance(self.account_number, Unset):
            account_number = UNSET
        else:
            account_number = self.account_number

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        company_name: None | str | Unset
        if isinstance(self.company_name, Unset):
            company_name = UNSET
        else:
            company_name = self.company_name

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

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        billing_address: None | str | Unset
        if isinstance(self.billing_address, Unset):
            billing_address = UNSET
        else:
            billing_address = self.billing_address

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        balance: None | str | Unset
        if isinstance(self.balance, Unset):
            balance = UNSET
        else:
            balance = self.balance

        project_count: None | str | Unset
        if isinstance(self.project_count, Unset):
            project_count = UNSET
        else:
            project_count = self.project_count

        tags: list[int | None] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item: int | None
                tags_type_0_item = tags_type_0_item_data
                tags.append(tags_type_0_item)

        else:
            tags = self.tags

        avg_days_to_get_paid: None | str | Unset
        if isinstance(self.avg_days_to_get_paid, Unset):
            avg_days_to_get_paid = UNSET
        else:
            avg_days_to_get_paid = self.avg_days_to_get_paid

        business_vat_id: None | str | Unset
        if isinstance(self.business_vat_id, Unset):
            business_vat_id = UNSET
        else:
            business_vat_id = self.business_vat_id

        siren: None | str | Unset
        if isinstance(self.siren, Unset):
            siren = UNSET
        else:
            siren = self.siren

        siret: None | str | Unset
        if isinstance(self.siret, Unset):
            siret = UNSET
        else:
            siret = self.siret

        rcs: None | str | Unset
        if isinstance(self.rcs, Unset):
            rcs = UNSET
        else:
            rcs = self.rcs

        sage_id: None | str | Unset
        if isinstance(self.sage_id, Unset):
            sage_id = UNSET
        else:
            sage_id = self.sage_id

        quickbooks_id: None | str | Unset
        if isinstance(self.quickbooks_id, Unset):
            quickbooks_id = UNSET
        else:
            quickbooks_id = self.quickbooks_id

        delivery_address: None | str | Unset
        if isinstance(self.delivery_address, Unset):
            delivery_address = UNSET
        else:
            delivery_address = self.delivery_address

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        postal_code: None | str | Unset
        if isinstance(self.postal_code, Unset):
            postal_code = UNSET
        else:
            postal_code = self.postal_code

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        tags_details: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.tags_details, Unset):
            tags_details = UNSET
        elif isinstance(self.tags_details, list):
            tags_details = []
            for tags_details_type_0_item_data in self.tags_details:
                tags_details_type_0_item: dict[str, Any] | None
                if isinstance(tags_details_type_0_item_data, Tag):
                    tags_details_type_0_item = tags_details_type_0_item_data.to_dict()
                else:
                    tags_details_type_0_item = tags_details_type_0_item_data
                tags_details.append(tags_details_type_0_item)

        else:
            tags_details = self.tags_details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pk is not UNSET:
            field_dict["pk"] = pk
        if id is not UNSET:
            field_dict["id"] = id
        if is_internal is not UNSET:
            field_dict["is_internal"] = is_internal
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if currency is not UNSET:
            field_dict["currency"] = currency
        if currency_detail is not UNSET:
            field_dict["currency_detail"] = currency_detail
        if group is not UNSET:
            field_dict["group"] = group
        if group_display is not UNSET:
            field_dict["group_display"] = group_display
        if display is not UNSET:
            field_dict["display"] = display
        if currency_display is not UNSET:
            field_dict["currency_display"] = currency_display
        if number is not UNSET:
            field_dict["number"] = number
        if account_number is not UNSET:
            field_dict["account_number"] = account_number
        if phone is not UNSET:
            field_dict["phone"] = phone
        if name is not UNSET:
            field_dict["name"] = name
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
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
        if email is not UNSET:
            field_dict["email"] = email
        if address is not UNSET:
            field_dict["address"] = address
        if billing_address is not UNSET:
            field_dict["billing_address"] = billing_address
        if notes is not UNSET:
            field_dict["notes"] = notes
        if balance is not UNSET:
            field_dict["balance"] = balance
        if project_count is not UNSET:
            field_dict["project_count"] = project_count
        if tags is not UNSET:
            field_dict["tags"] = tags
        if avg_days_to_get_paid is not UNSET:
            field_dict["avg_days_to_get_paid"] = avg_days_to_get_paid
        if business_vat_id is not UNSET:
            field_dict["business_vat_id"] = business_vat_id
        if siren is not UNSET:
            field_dict["siren"] = siren
        if siret is not UNSET:
            field_dict["siret"] = siret
        if rcs is not UNSET:
            field_dict["rcs"] = rcs
        if sage_id is not UNSET:
            field_dict["sage_id"] = sage_id
        if quickbooks_id is not UNSET:
            field_dict["quickbooks_id"] = quickbooks_id
        if delivery_address is not UNSET:
            field_dict["delivery_address"] = delivery_address
        if city is not UNSET:
            field_dict["city"] = city
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if country is not UNSET:
            field_dict["country"] = country
        if tags_details is not UNSET:
            field_dict["tags_details"] = tags_details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contact import Contact
        from ..models.currency import Currency
        from ..models.tag import Tag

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

        def _parse_is_internal(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_internal = _parse_is_internal(d.pop("is_internal", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_currency_detail(data: object) -> Currency | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                currency_detail_type_1 = Currency.from_dict(data)

                return currency_detail_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Currency | None | Unset, data)

        currency_detail = _parse_currency_detail(d.pop("currency_detail", UNSET))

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

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_currency_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_display = _parse_currency_display(d.pop("currency_display", UNSET))

        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_account_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_number = _parse_account_number(d.pop("account_number", UNSET))

        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_name = _parse_company_name(d.pop("company_name", UNSET))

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

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_billing_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_address = _parse_billing_address(d.pop("billing_address", UNSET))

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        def _parse_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        balance = _parse_balance(d.pop("balance", UNSET))

        def _parse_project_count(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_count = _parse_project_count(d.pop("project_count", UNSET))

        def _parse_tags(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in _tags_type_0:

                    def _parse_tags_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    tags_type_0_item = _parse_tags_type_0_item(tags_type_0_item_data)

                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_avg_days_to_get_paid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avg_days_to_get_paid = _parse_avg_days_to_get_paid(d.pop("avg_days_to_get_paid", UNSET))

        def _parse_business_vat_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        business_vat_id = _parse_business_vat_id(d.pop("business_vat_id", UNSET))

        def _parse_siren(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        siren = _parse_siren(d.pop("siren", UNSET))

        def _parse_siret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        siret = _parse_siret(d.pop("siret", UNSET))

        def _parse_rcs(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rcs = _parse_rcs(d.pop("rcs", UNSET))

        def _parse_sage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sage_id = _parse_sage_id(d.pop("sage_id", UNSET))

        def _parse_quickbooks_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quickbooks_id = _parse_quickbooks_id(d.pop("quickbooks_id", UNSET))

        def _parse_delivery_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_address = _parse_delivery_address(d.pop("delivery_address", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))

        def _parse_postal_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        postal_code = _parse_postal_code(d.pop("postal_code", UNSET))

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))

        def _parse_tags_details(data: object) -> list[None | Tag] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_details_type_0 = []
                _tags_details_type_0 = data
                for tags_details_type_0_item_data in _tags_details_type_0:

                    def _parse_tags_details_type_0_item(data: object) -> None | Tag:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            tags_details_type_0_item_type_1 = Tag.from_dict(data)

                            return tags_details_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | Tag, data)

                    tags_details_type_0_item = _parse_tags_details_type_0_item(
                        tags_details_type_0_item_data
                    )

                    tags_details_type_0.append(tags_details_type_0_item)

                return tags_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | Tag] | None | Unset, data)

        tags_details = _parse_tags_details(d.pop("tags_details", UNSET))

        client_output = cls(
            pk=pk,
            id=id,
            is_internal=is_internal,
            api_url=api_url,
            currency=currency,
            currency_detail=currency_detail,
            group=group,
            group_display=group_display,
            display=display,
            currency_display=currency_display,
            number=number,
            account_number=account_number,
            phone=phone,
            name=name,
            company_name=company_name,
            default_contact=default_contact,
            default_contact_detail=default_contact_detail,
            contact_name=contact_name,
            contact_email=contact_email,
            contact_phone=contact_phone,
            email=email,
            address=address,
            billing_address=billing_address,
            notes=notes,
            balance=balance,
            project_count=project_count,
            tags=tags,
            avg_days_to_get_paid=avg_days_to_get_paid,
            business_vat_id=business_vat_id,
            siren=siren,
            siret=siret,
            rcs=rcs,
            sage_id=sage_id,
            quickbooks_id=quickbooks_id,
            delivery_address=delivery_address,
            city=city,
            postal_code=postal_code,
            country=country,
            tags_details=tags_details,
        )

        client_output.additional_properties = d
        return client_output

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
