from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.patched_expense_category_input_request_vat import (
    PatchedExpenseCategoryInputRequestVat,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedExpenseCategoryInputRequest")


@_attrs_define
class PatchedExpenseCategoryInputRequest:
    """
    Attributes:
        name (None | str | Unset):
        name_en (None | str | Unset):
        name_fr (None | str | Unset):
        accounting_code (None | str | Unset):
        expense_accounts (list[int | None] | None | Unset):
        tax_accounts (list[int | None] | None | Unset):
        vat (PatchedExpenseCategoryInputRequestVat | Unset): * `optional` - Optionnel
            * `required` - Obligatoire
            * `disabled` - Désactivé
    """

    name: None | str | Unset = UNSET
    name_en: None | str | Unset = UNSET
    name_fr: None | str | Unset = UNSET
    accounting_code: None | str | Unset = UNSET
    expense_accounts: list[int | None] | None | Unset = UNSET
    tax_accounts: list[int | None] | None | Unset = UNSET
    vat: PatchedExpenseCategoryInputRequestVat | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        name_en: None | str | Unset
        if isinstance(self.name_en, Unset):
            name_en = UNSET
        else:
            name_en = self.name_en

        name_fr: None | str | Unset
        if isinstance(self.name_fr, Unset):
            name_fr = UNSET
        else:
            name_fr = self.name_fr

        accounting_code: None | str | Unset
        if isinstance(self.accounting_code, Unset):
            accounting_code = UNSET
        else:
            accounting_code = self.accounting_code

        expense_accounts: list[int | None] | None | Unset
        if isinstance(self.expense_accounts, Unset):
            expense_accounts = UNSET
        elif isinstance(self.expense_accounts, list):
            expense_accounts = []
            for expense_accounts_type_0_item_data in self.expense_accounts:
                expense_accounts_type_0_item: int | None
                expense_accounts_type_0_item = expense_accounts_type_0_item_data
                expense_accounts.append(expense_accounts_type_0_item)

        else:
            expense_accounts = self.expense_accounts

        tax_accounts: list[int | None] | None | Unset
        if isinstance(self.tax_accounts, Unset):
            tax_accounts = UNSET
        elif isinstance(self.tax_accounts, list):
            tax_accounts = []
            for tax_accounts_type_0_item_data in self.tax_accounts:
                tax_accounts_type_0_item: int | None
                tax_accounts_type_0_item = tax_accounts_type_0_item_data
                tax_accounts.append(tax_accounts_type_0_item)

        else:
            tax_accounts = self.tax_accounts

        vat: str | Unset = UNSET
        if not isinstance(self.vat, Unset):
            vat = self.vat.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if name_en is not UNSET:
            field_dict["name_en"] = name_en
        if name_fr is not UNSET:
            field_dict["name_fr"] = name_fr
        if accounting_code is not UNSET:
            field_dict["accounting_code"] = accounting_code
        if expense_accounts is not UNSET:
            field_dict["expense_accounts"] = expense_accounts
        if tax_accounts is not UNSET:
            field_dict["tax_accounts"] = tax_accounts
        if vat is not UNSET:
            field_dict["vat"] = vat

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_name_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_en = _parse_name_en(d.pop("name_en", UNSET))

        def _parse_name_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_fr = _parse_name_fr(d.pop("name_fr", UNSET))

        def _parse_accounting_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accounting_code = _parse_accounting_code(d.pop("accounting_code", UNSET))

        def _parse_expense_accounts(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expense_accounts_type_0 = []
                _expense_accounts_type_0 = data
                for expense_accounts_type_0_item_data in _expense_accounts_type_0:

                    def _parse_expense_accounts_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    expense_accounts_type_0_item = _parse_expense_accounts_type_0_item(
                        expense_accounts_type_0_item_data
                    )

                    expense_accounts_type_0.append(expense_accounts_type_0_item)

                return expense_accounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        expense_accounts = _parse_expense_accounts(d.pop("expense_accounts", UNSET))

        def _parse_tax_accounts(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tax_accounts_type_0 = []
                _tax_accounts_type_0 = data
                for tax_accounts_type_0_item_data in _tax_accounts_type_0:

                    def _parse_tax_accounts_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    tax_accounts_type_0_item = _parse_tax_accounts_type_0_item(
                        tax_accounts_type_0_item_data
                    )

                    tax_accounts_type_0.append(tax_accounts_type_0_item)

                return tax_accounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        tax_accounts = _parse_tax_accounts(d.pop("tax_accounts", UNSET))

        _vat = d.pop("vat", UNSET)
        vat: PatchedExpenseCategoryInputRequestVat | Unset
        if isinstance(_vat, Unset):
            vat = UNSET
        else:
            vat = PatchedExpenseCategoryInputRequestVat(_vat)

        patched_expense_category_input_request = cls(
            name=name,
            name_en=name_en,
            name_fr=name_fr,
            accounting_code=accounting_code,
            expense_accounts=expense_accounts,
            tax_accounts=tax_accounts,
            vat=vat,
        )

        patched_expense_category_input_request.additional_properties = d
        return patched_expense_category_input_request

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
