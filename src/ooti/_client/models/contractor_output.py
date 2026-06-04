from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractorOutput")


@_attrs_define
class ContractorOutput:
    """
    Attributes:
        id (int | None | Unset):
        api_url (None | str | Unset):
        absolute_url (None | str | Unset):
        display (None | str | Unset):
        identity_team (int | None | Unset):
        currency (int | None | Unset):
        currency_detail (None | str | Unset):
        name (None | str | Unset):
        photo (None | str | Unset):
        email (None | str | Unset):
        address (None | str | Unset):
        telephone (None | str | Unset):
        iban (None | str | Unset):
        bic (None | str | Unset):
        number (None | str | Unset):
        is_company (bool | None | Unset):
        is_internal (bool | None | Unset):
        projects_tags (None | str | Unset):
        jobs_budgeted (None | str | Unset):
        is_deletable (None | str | Unset):
        tags (list[int | None] | None | Unset):
        tag_details (None | str | Unset):
        invoices_unpaid (None | str | Unset):
        default_expense_accounts (list[int | None] | None | Unset):
        default_expense_tax_accounts (list[int | None] | None | Unset):
    """

    id: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    absolute_url: None | str | Unset = UNSET
    display: None | str | Unset = UNSET
    identity_team: int | None | Unset = UNSET
    currency: int | None | Unset = UNSET
    currency_detail: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    photo: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    telephone: None | str | Unset = UNSET
    iban: None | str | Unset = UNSET
    bic: None | str | Unset = UNSET
    number: None | str | Unset = UNSET
    is_company: bool | None | Unset = UNSET
    is_internal: bool | None | Unset = UNSET
    projects_tags: None | str | Unset = UNSET
    jobs_budgeted: None | str | Unset = UNSET
    is_deletable: None | str | Unset = UNSET
    tags: list[int | None] | None | Unset = UNSET
    tag_details: None | str | Unset = UNSET
    invoices_unpaid: None | str | Unset = UNSET
    default_expense_accounts: list[int | None] | None | Unset = UNSET
    default_expense_tax_accounts: list[int | None] | None | Unset = UNSET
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

        absolute_url: None | str | Unset
        if isinstance(self.absolute_url, Unset):
            absolute_url = UNSET
        else:
            absolute_url = self.absolute_url

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        identity_team: int | None | Unset
        if isinstance(self.identity_team, Unset):
            identity_team = UNSET
        else:
            identity_team = self.identity_team

        currency: int | None | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        currency_detail: None | str | Unset
        if isinstance(self.currency_detail, Unset):
            currency_detail = UNSET
        else:
            currency_detail = self.currency_detail

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        photo: None | str | Unset
        if isinstance(self.photo, Unset):
            photo = UNSET
        else:
            photo = self.photo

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

        telephone: None | str | Unset
        if isinstance(self.telephone, Unset):
            telephone = UNSET
        else:
            telephone = self.telephone

        iban: None | str | Unset
        if isinstance(self.iban, Unset):
            iban = UNSET
        else:
            iban = self.iban

        bic: None | str | Unset
        if isinstance(self.bic, Unset):
            bic = UNSET
        else:
            bic = self.bic

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        is_company: bool | None | Unset
        if isinstance(self.is_company, Unset):
            is_company = UNSET
        else:
            is_company = self.is_company

        is_internal: bool | None | Unset
        if isinstance(self.is_internal, Unset):
            is_internal = UNSET
        else:
            is_internal = self.is_internal

        projects_tags: None | str | Unset
        if isinstance(self.projects_tags, Unset):
            projects_tags = UNSET
        else:
            projects_tags = self.projects_tags

        jobs_budgeted: None | str | Unset
        if isinstance(self.jobs_budgeted, Unset):
            jobs_budgeted = UNSET
        else:
            jobs_budgeted = self.jobs_budgeted

        is_deletable: None | str | Unset
        if isinstance(self.is_deletable, Unset):
            is_deletable = UNSET
        else:
            is_deletable = self.is_deletable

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

        tag_details: None | str | Unset
        if isinstance(self.tag_details, Unset):
            tag_details = UNSET
        else:
            tag_details = self.tag_details

        invoices_unpaid: None | str | Unset
        if isinstance(self.invoices_unpaid, Unset):
            invoices_unpaid = UNSET
        else:
            invoices_unpaid = self.invoices_unpaid

        default_expense_accounts: list[int | None] | None | Unset
        if isinstance(self.default_expense_accounts, Unset):
            default_expense_accounts = UNSET
        elif isinstance(self.default_expense_accounts, list):
            default_expense_accounts = []
            for default_expense_accounts_type_0_item_data in self.default_expense_accounts:
                default_expense_accounts_type_0_item: int | None
                default_expense_accounts_type_0_item = default_expense_accounts_type_0_item_data
                default_expense_accounts.append(default_expense_accounts_type_0_item)

        else:
            default_expense_accounts = self.default_expense_accounts

        default_expense_tax_accounts: list[int | None] | None | Unset
        if isinstance(self.default_expense_tax_accounts, Unset):
            default_expense_tax_accounts = UNSET
        elif isinstance(self.default_expense_tax_accounts, list):
            default_expense_tax_accounts = []
            for default_expense_tax_accounts_type_0_item_data in self.default_expense_tax_accounts:
                default_expense_tax_accounts_type_0_item: int | None
                default_expense_tax_accounts_type_0_item = (
                    default_expense_tax_accounts_type_0_item_data
                )
                default_expense_tax_accounts.append(default_expense_tax_accounts_type_0_item)

        else:
            default_expense_tax_accounts = self.default_expense_tax_accounts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if display is not UNSET:
            field_dict["display"] = display
        if identity_team is not UNSET:
            field_dict["identity_team"] = identity_team
        if currency is not UNSET:
            field_dict["currency"] = currency
        if currency_detail is not UNSET:
            field_dict["currency_detail"] = currency_detail
        if name is not UNSET:
            field_dict["name"] = name
        if photo is not UNSET:
            field_dict["photo"] = photo
        if email is not UNSET:
            field_dict["email"] = email
        if address is not UNSET:
            field_dict["address"] = address
        if telephone is not UNSET:
            field_dict["telephone"] = telephone
        if iban is not UNSET:
            field_dict["iban"] = iban
        if bic is not UNSET:
            field_dict["bic"] = bic
        if number is not UNSET:
            field_dict["number"] = number
        if is_company is not UNSET:
            field_dict["is_company"] = is_company
        if is_internal is not UNSET:
            field_dict["is_internal"] = is_internal
        if projects_tags is not UNSET:
            field_dict["projects_tags"] = projects_tags
        if jobs_budgeted is not UNSET:
            field_dict["jobs_budgeted"] = jobs_budgeted
        if is_deletable is not UNSET:
            field_dict["is_deletable"] = is_deletable
        if tags is not UNSET:
            field_dict["tags"] = tags
        if tag_details is not UNSET:
            field_dict["tag_details"] = tag_details
        if invoices_unpaid is not UNSET:
            field_dict["invoices_unpaid"] = invoices_unpaid
        if default_expense_accounts is not UNSET:
            field_dict["default_expense_accounts"] = default_expense_accounts
        if default_expense_tax_accounts is not UNSET:
            field_dict["default_expense_tax_accounts"] = default_expense_tax_accounts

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

        def _parse_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_url = _parse_absolute_url(d.pop("absolute_url", UNSET))

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_identity_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        identity_team = _parse_identity_team(d.pop("identity_team", UNSET))

        def _parse_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_currency_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_detail = _parse_currency_detail(d.pop("currency_detail", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo = _parse_photo(d.pop("photo", UNSET))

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

        def _parse_telephone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        telephone = _parse_telephone(d.pop("telephone", UNSET))

        def _parse_iban(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        iban = _parse_iban(d.pop("iban", UNSET))

        def _parse_bic(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bic = _parse_bic(d.pop("bic", UNSET))

        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_is_company(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_company = _parse_is_company(d.pop("is_company", UNSET))

        def _parse_is_internal(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_internal = _parse_is_internal(d.pop("is_internal", UNSET))

        def _parse_projects_tags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        projects_tags = _parse_projects_tags(d.pop("projects_tags", UNSET))

        def _parse_jobs_budgeted(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        jobs_budgeted = _parse_jobs_budgeted(d.pop("jobs_budgeted", UNSET))

        def _parse_is_deletable(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_deletable = _parse_is_deletable(d.pop("is_deletable", UNSET))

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

        def _parse_tag_details(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag_details = _parse_tag_details(d.pop("tag_details", UNSET))

        def _parse_invoices_unpaid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoices_unpaid = _parse_invoices_unpaid(d.pop("invoices_unpaid", UNSET))

        def _parse_default_expense_accounts(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_expense_accounts_type_0 = []
                _default_expense_accounts_type_0 = data
                for default_expense_accounts_type_0_item_data in _default_expense_accounts_type_0:

                    def _parse_default_expense_accounts_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    default_expense_accounts_type_0_item = (
                        _parse_default_expense_accounts_type_0_item(
                            default_expense_accounts_type_0_item_data
                        )
                    )

                    default_expense_accounts_type_0.append(default_expense_accounts_type_0_item)

                return default_expense_accounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        default_expense_accounts = _parse_default_expense_accounts(
            d.pop("default_expense_accounts", UNSET)
        )

        def _parse_default_expense_tax_accounts(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_expense_tax_accounts_type_0 = []
                _default_expense_tax_accounts_type_0 = data
                for (
                    default_expense_tax_accounts_type_0_item_data
                ) in _default_expense_tax_accounts_type_0:

                    def _parse_default_expense_tax_accounts_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    default_expense_tax_accounts_type_0_item = (
                        _parse_default_expense_tax_accounts_type_0_item(
                            default_expense_tax_accounts_type_0_item_data
                        )
                    )

                    default_expense_tax_accounts_type_0.append(
                        default_expense_tax_accounts_type_0_item
                    )

                return default_expense_tax_accounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        default_expense_tax_accounts = _parse_default_expense_tax_accounts(
            d.pop("default_expense_tax_accounts", UNSET)
        )

        contractor_output = cls(
            id=id,
            api_url=api_url,
            absolute_url=absolute_url,
            display=display,
            identity_team=identity_team,
            currency=currency,
            currency_detail=currency_detail,
            name=name,
            photo=photo,
            email=email,
            address=address,
            telephone=telephone,
            iban=iban,
            bic=bic,
            number=number,
            is_company=is_company,
            is_internal=is_internal,
            projects_tags=projects_tags,
            jobs_budgeted=jobs_budgeted,
            is_deletable=is_deletable,
            tags=tags,
            tag_details=tag_details,
            invoices_unpaid=invoices_unpaid,
            default_expense_accounts=default_expense_accounts,
            default_expense_tax_accounts=default_expense_tax_accounts,
        )

        contractor_output.additional_properties = d
        return contractor_output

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
