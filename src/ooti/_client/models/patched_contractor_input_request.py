from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="PatchedContractorInputRequest")


@_attrs_define
class PatchedContractorInputRequest:
    """
    Attributes:
        identity_team (int | None | Unset):
        currency (int | None | Unset):
        default_expense_accounts (list[int | None] | None | Unset):
        default_expense_tax_accounts (list[int | None] | None | Unset):
        name (None | str | Unset):
        photo (File | None | Unset):
        email (None | str | Unset):
        address (None | str | Unset):
        telephone (None | str | Unset):
        iban (None | str | Unset):
        bic (None | str | Unset):
        number (None | str | Unset):
        tags (list[int | None] | None | Unset):
    """

    identity_team: int | None | Unset = UNSET
    currency: int | None | Unset = UNSET
    default_expense_accounts: list[int | None] | None | Unset = UNSET
    default_expense_tax_accounts: list[int | None] | None | Unset = UNSET
    name: None | str | Unset = UNSET
    photo: File | None | Unset = UNSET
    email: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    telephone: None | str | Unset = UNSET
    iban: None | str | Unset = UNSET
    bic: None | str | Unset = UNSET
    number: None | str | Unset = UNSET
    tags: list[int | None] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        photo: FileTypes | None | Unset
        if isinstance(self.photo, Unset):
            photo = UNSET
        elif isinstance(self.photo, File):
            photo = self.photo.to_tuple()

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if identity_team is not UNSET:
            field_dict["identity_team"] = identity_team
        if currency is not UNSET:
            field_dict["currency"] = currency
        if default_expense_accounts is not UNSET:
            field_dict["default_expense_accounts"] = default_expense_accounts
        if default_expense_tax_accounts is not UNSET:
            field_dict["default_expense_tax_accounts"] = default_expense_tax_accounts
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
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_photo(data: object) -> File | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, bytes):
                    raise TypeError()
                photo_type_0 = File(payload=BytesIO(data))

                return photo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(File | None | Unset, data)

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

        patched_contractor_input_request = cls(
            identity_team=identity_team,
            currency=currency,
            default_expense_accounts=default_expense_accounts,
            default_expense_tax_accounts=default_expense_tax_accounts,
            name=name,
            photo=photo,
            email=email,
            address=address,
            telephone=telephone,
            iban=iban,
            bic=bic,
            number=number,
            tags=tags,
        )

        patched_contractor_input_request.additional_properties = d
        return patched_contractor_input_request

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
