from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.expense_group_output_is_validated import ExpenseGroupOutputIsValidated
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExpenseGroupOutput")


@_attrs_define
class ExpenseGroupOutput:
    """
    Attributes:
        absolute_url (None | str | Unset):
        detail_url (None | str | Unset):
        expenses_url (None | str | Unset):
        api_url (None | str | Unset):
        billable_amount (None | str | Unset):
        can_sign_expenses (None | str | Unset):
        code (None | str | Unset):
        created_at (None | str | Unset):
        created_at_standard (datetime.date | None | Unset):
        description_short (None | str | Unset):
        description (None | str | Unset):
        id (int | None | Unset):
        is_billed (bool | None | Unset):
        is_reimbursed (bool | None | Unset):
        is_validated (ExpenseGroupOutputIsValidated | Unset): * `` - Aucun
            * `Y` - Validé
            * `N` - Refusé
        is_treated (bool | None | Unset):
        is_draft (bool | None | Unset):
        orguser (None | str | Unset):
        orguser_name (None | str | Unset):
        payment_date (datetime.date | None | Unset):
        project_title (None | str | Unset):
        project_sage_id (None | str | Unset):
        project (int | None | Unset):
        team (int | None | Unset):
        team_display (None | str | Unset):
        team_detail (None | str | Unset):
        reimbursable_amount (None | str | Unset):
        reimburse_date (datetime.date | None | Unset):
        total (None | str | Unset):
        pdfs (None | str | Unset):
        pdfs_urls (None | str | Unset):
        is_agency_cost (bool | None | Unset):
        has_duplicate_receipt (None | str | Unset):
        sage_id (None | str | Unset):
        accounts (None | str | Unset):
        requested_on (datetime.date | None | Unset):
        is_signed (bool | None | Unset):
        validated_by (int | None | Unset):
        validated_on (datetime.date | None | Unset):
        validated_by_display (None | str | Unset):
    """

    absolute_url: None | str | Unset = UNSET
    detail_url: None | str | Unset = UNSET
    expenses_url: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    billable_amount: None | str | Unset = UNSET
    can_sign_expenses: None | str | Unset = UNSET
    code: None | str | Unset = UNSET
    created_at: None | str | Unset = UNSET
    created_at_standard: datetime.date | None | Unset = UNSET
    description_short: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    id: int | None | Unset = UNSET
    is_billed: bool | None | Unset = UNSET
    is_reimbursed: bool | None | Unset = UNSET
    is_validated: ExpenseGroupOutputIsValidated | Unset = UNSET
    is_treated: bool | None | Unset = UNSET
    is_draft: bool | None | Unset = UNSET
    orguser: None | str | Unset = UNSET
    orguser_name: None | str | Unset = UNSET
    payment_date: datetime.date | None | Unset = UNSET
    project_title: None | str | Unset = UNSET
    project_sage_id: None | str | Unset = UNSET
    project: int | None | Unset = UNSET
    team: int | None | Unset = UNSET
    team_display: None | str | Unset = UNSET
    team_detail: None | str | Unset = UNSET
    reimbursable_amount: None | str | Unset = UNSET
    reimburse_date: datetime.date | None | Unset = UNSET
    total: None | str | Unset = UNSET
    pdfs: None | str | Unset = UNSET
    pdfs_urls: None | str | Unset = UNSET
    is_agency_cost: bool | None | Unset = UNSET
    has_duplicate_receipt: None | str | Unset = UNSET
    sage_id: None | str | Unset = UNSET
    accounts: None | str | Unset = UNSET
    requested_on: datetime.date | None | Unset = UNSET
    is_signed: bool | None | Unset = UNSET
    validated_by: int | None | Unset = UNSET
    validated_on: datetime.date | None | Unset = UNSET
    validated_by_display: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        absolute_url: None | str | Unset
        if isinstance(self.absolute_url, Unset):
            absolute_url = UNSET
        else:
            absolute_url = self.absolute_url

        detail_url: None | str | Unset
        if isinstance(self.detail_url, Unset):
            detail_url = UNSET
        else:
            detail_url = self.detail_url

        expenses_url: None | str | Unset
        if isinstance(self.expenses_url, Unset):
            expenses_url = UNSET
        else:
            expenses_url = self.expenses_url

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        billable_amount: None | str | Unset
        if isinstance(self.billable_amount, Unset):
            billable_amount = UNSET
        else:
            billable_amount = self.billable_amount

        can_sign_expenses: None | str | Unset
        if isinstance(self.can_sign_expenses, Unset):
            can_sign_expenses = UNSET
        else:
            can_sign_expenses = self.can_sign_expenses

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        created_at_standard: None | str | Unset
        if isinstance(self.created_at_standard, Unset):
            created_at_standard = UNSET
        elif isinstance(self.created_at_standard, datetime.date):
            created_at_standard = self.created_at_standard.isoformat()
        else:
            created_at_standard = self.created_at_standard

        description_short: None | str | Unset
        if isinstance(self.description_short, Unset):
            description_short = UNSET
        else:
            description_short = self.description_short

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        is_billed: bool | None | Unset
        if isinstance(self.is_billed, Unset):
            is_billed = UNSET
        else:
            is_billed = self.is_billed

        is_reimbursed: bool | None | Unset
        if isinstance(self.is_reimbursed, Unset):
            is_reimbursed = UNSET
        else:
            is_reimbursed = self.is_reimbursed

        is_validated: str | Unset = UNSET
        if not isinstance(self.is_validated, Unset):
            is_validated = self.is_validated.value

        is_treated: bool | None | Unset
        if isinstance(self.is_treated, Unset):
            is_treated = UNSET
        else:
            is_treated = self.is_treated

        is_draft: bool | None | Unset
        if isinstance(self.is_draft, Unset):
            is_draft = UNSET
        else:
            is_draft = self.is_draft

        orguser: None | str | Unset
        if isinstance(self.orguser, Unset):
            orguser = UNSET
        else:
            orguser = self.orguser

        orguser_name: None | str | Unset
        if isinstance(self.orguser_name, Unset):
            orguser_name = UNSET
        else:
            orguser_name = self.orguser_name

        payment_date: None | str | Unset
        if isinstance(self.payment_date, Unset):
            payment_date = UNSET
        elif isinstance(self.payment_date, datetime.date):
            payment_date = self.payment_date.isoformat()
        else:
            payment_date = self.payment_date

        project_title: None | str | Unset
        if isinstance(self.project_title, Unset):
            project_title = UNSET
        else:
            project_title = self.project_title

        project_sage_id: None | str | Unset
        if isinstance(self.project_sage_id, Unset):
            project_sage_id = UNSET
        else:
            project_sage_id = self.project_sage_id

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        team_display: None | str | Unset
        if isinstance(self.team_display, Unset):
            team_display = UNSET
        else:
            team_display = self.team_display

        team_detail: None | str | Unset
        if isinstance(self.team_detail, Unset):
            team_detail = UNSET
        else:
            team_detail = self.team_detail

        reimbursable_amount: None | str | Unset
        if isinstance(self.reimbursable_amount, Unset):
            reimbursable_amount = UNSET
        else:
            reimbursable_amount = self.reimbursable_amount

        reimburse_date: None | str | Unset
        if isinstance(self.reimburse_date, Unset):
            reimburse_date = UNSET
        elif isinstance(self.reimburse_date, datetime.date):
            reimburse_date = self.reimburse_date.isoformat()
        else:
            reimburse_date = self.reimburse_date

        total: None | str | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        pdfs: None | str | Unset
        if isinstance(self.pdfs, Unset):
            pdfs = UNSET
        else:
            pdfs = self.pdfs

        pdfs_urls: None | str | Unset
        if isinstance(self.pdfs_urls, Unset):
            pdfs_urls = UNSET
        else:
            pdfs_urls = self.pdfs_urls

        is_agency_cost: bool | None | Unset
        if isinstance(self.is_agency_cost, Unset):
            is_agency_cost = UNSET
        else:
            is_agency_cost = self.is_agency_cost

        has_duplicate_receipt: None | str | Unset
        if isinstance(self.has_duplicate_receipt, Unset):
            has_duplicate_receipt = UNSET
        else:
            has_duplicate_receipt = self.has_duplicate_receipt

        sage_id: None | str | Unset
        if isinstance(self.sage_id, Unset):
            sage_id = UNSET
        else:
            sage_id = self.sage_id

        accounts: None | str | Unset
        if isinstance(self.accounts, Unset):
            accounts = UNSET
        else:
            accounts = self.accounts

        requested_on: None | str | Unset
        if isinstance(self.requested_on, Unset):
            requested_on = UNSET
        elif isinstance(self.requested_on, datetime.date):
            requested_on = self.requested_on.isoformat()
        else:
            requested_on = self.requested_on

        is_signed: bool | None | Unset
        if isinstance(self.is_signed, Unset):
            is_signed = UNSET
        else:
            is_signed = self.is_signed

        validated_by: int | None | Unset
        if isinstance(self.validated_by, Unset):
            validated_by = UNSET
        else:
            validated_by = self.validated_by

        validated_on: None | str | Unset
        if isinstance(self.validated_on, Unset):
            validated_on = UNSET
        elif isinstance(self.validated_on, datetime.date):
            validated_on = self.validated_on.isoformat()
        else:
            validated_on = self.validated_on

        validated_by_display: None | str | Unset
        if isinstance(self.validated_by_display, Unset):
            validated_by_display = UNSET
        else:
            validated_by_display = self.validated_by_display

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if detail_url is not UNSET:
            field_dict["detail_url"] = detail_url
        if expenses_url is not UNSET:
            field_dict["expenses_url"] = expenses_url
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if billable_amount is not UNSET:
            field_dict["billable_amount"] = billable_amount
        if can_sign_expenses is not UNSET:
            field_dict["can_sign_expenses"] = can_sign_expenses
        if code is not UNSET:
            field_dict["code"] = code
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_at_standard is not UNSET:
            field_dict["created_at_standard"] = created_at_standard
        if description_short is not UNSET:
            field_dict["description_short"] = description_short
        if description is not UNSET:
            field_dict["description"] = description
        if id is not UNSET:
            field_dict["id"] = id
        if is_billed is not UNSET:
            field_dict["is_billed"] = is_billed
        if is_reimbursed is not UNSET:
            field_dict["is_reimbursed"] = is_reimbursed
        if is_validated is not UNSET:
            field_dict["is_validated"] = is_validated
        if is_treated is not UNSET:
            field_dict["is_treated"] = is_treated
        if is_draft is not UNSET:
            field_dict["is_draft"] = is_draft
        if orguser is not UNSET:
            field_dict["orguser"] = orguser
        if orguser_name is not UNSET:
            field_dict["orguser_name"] = orguser_name
        if payment_date is not UNSET:
            field_dict["payment_date"] = payment_date
        if project_title is not UNSET:
            field_dict["project_title"] = project_title
        if project_sage_id is not UNSET:
            field_dict["project_sage_id"] = project_sage_id
        if project is not UNSET:
            field_dict["project"] = project
        if team is not UNSET:
            field_dict["team"] = team
        if team_display is not UNSET:
            field_dict["team_display"] = team_display
        if team_detail is not UNSET:
            field_dict["team_detail"] = team_detail
        if reimbursable_amount is not UNSET:
            field_dict["reimbursable_amount"] = reimbursable_amount
        if reimburse_date is not UNSET:
            field_dict["reimburse_date"] = reimburse_date
        if total is not UNSET:
            field_dict["total"] = total
        if pdfs is not UNSET:
            field_dict["pdfs"] = pdfs
        if pdfs_urls is not UNSET:
            field_dict["pdfs_urls"] = pdfs_urls
        if is_agency_cost is not UNSET:
            field_dict["is_agency_cost"] = is_agency_cost
        if has_duplicate_receipt is not UNSET:
            field_dict["has_duplicate_receipt"] = has_duplicate_receipt
        if sage_id is not UNSET:
            field_dict["sage_id"] = sage_id
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if requested_on is not UNSET:
            field_dict["requested_on"] = requested_on
        if is_signed is not UNSET:
            field_dict["is_signed"] = is_signed
        if validated_by is not UNSET:
            field_dict["validated_by"] = validated_by
        if validated_on is not UNSET:
            field_dict["validated_on"] = validated_on
        if validated_by_display is not UNSET:
            field_dict["validated_by_display"] = validated_by_display

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_url = _parse_absolute_url(d.pop("absolute_url", UNSET))

        def _parse_detail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail_url = _parse_detail_url(d.pop("detail_url", UNSET))

        def _parse_expenses_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expenses_url = _parse_expenses_url(d.pop("expenses_url", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_billable_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billable_amount = _parse_billable_amount(d.pop("billable_amount", UNSET))

        def _parse_can_sign_expenses(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        can_sign_expenses = _parse_can_sign_expenses(d.pop("can_sign_expenses", UNSET))

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_created_at_standard(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_standard_type_0 = datetime.date.fromisoformat(data)

                return created_at_standard_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        created_at_standard = _parse_created_at_standard(d.pop("created_at_standard", UNSET))

        def _parse_description_short(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description_short = _parse_description_short(d.pop("description_short", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_is_billed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_billed = _parse_is_billed(d.pop("is_billed", UNSET))

        def _parse_is_reimbursed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_reimbursed = _parse_is_reimbursed(d.pop("is_reimbursed", UNSET))

        _is_validated = d.pop("is_validated", UNSET)
        is_validated: ExpenseGroupOutputIsValidated | Unset
        if isinstance(_is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = ExpenseGroupOutputIsValidated(_is_validated)

        def _parse_is_treated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_treated = _parse_is_treated(d.pop("is_treated", UNSET))

        def _parse_is_draft(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_draft = _parse_is_draft(d.pop("is_draft", UNSET))

        def _parse_orguser(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser = _parse_orguser(d.pop("orguser", UNSET))

        def _parse_orguser_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_name = _parse_orguser_name(d.pop("orguser_name", UNSET))

        def _parse_payment_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_date_type_0 = datetime.date.fromisoformat(data)

                return payment_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        payment_date = _parse_payment_date(d.pop("payment_date", UNSET))

        def _parse_project_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_title = _parse_project_title(d.pop("project_title", UNSET))

        def _parse_project_sage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_sage_id = _parse_project_sage_id(d.pop("project_sage_id", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_team_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_display = _parse_team_display(d.pop("team_display", UNSET))

        def _parse_team_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_detail = _parse_team_detail(d.pop("team_detail", UNSET))

        def _parse_reimbursable_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reimbursable_amount = _parse_reimbursable_amount(d.pop("reimbursable_amount", UNSET))

        def _parse_reimburse_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reimburse_date_type_0 = datetime.date.fromisoformat(data)

                return reimburse_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        reimburse_date = _parse_reimburse_date(d.pop("reimburse_date", UNSET))

        def _parse_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total = _parse_total(d.pop("total", UNSET))

        def _parse_pdfs(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pdfs = _parse_pdfs(d.pop("pdfs", UNSET))

        def _parse_pdfs_urls(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pdfs_urls = _parse_pdfs_urls(d.pop("pdfs_urls", UNSET))

        def _parse_is_agency_cost(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_agency_cost = _parse_is_agency_cost(d.pop("is_agency_cost", UNSET))

        def _parse_has_duplicate_receipt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        has_duplicate_receipt = _parse_has_duplicate_receipt(d.pop("has_duplicate_receipt", UNSET))

        def _parse_sage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sage_id = _parse_sage_id(d.pop("sage_id", UNSET))

        def _parse_accounts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accounts = _parse_accounts(d.pop("accounts", UNSET))

        def _parse_requested_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_on_type_0 = datetime.date.fromisoformat(data)

                return requested_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        requested_on = _parse_requested_on(d.pop("requested_on", UNSET))

        def _parse_is_signed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_signed = _parse_is_signed(d.pop("is_signed", UNSET))

        def _parse_validated_by(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        validated_by = _parse_validated_by(d.pop("validated_by", UNSET))

        def _parse_validated_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                validated_on_type_0 = datetime.date.fromisoformat(data)

                return validated_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        validated_on = _parse_validated_on(d.pop("validated_on", UNSET))

        def _parse_validated_by_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        validated_by_display = _parse_validated_by_display(d.pop("validated_by_display", UNSET))

        expense_group_output = cls(
            absolute_url=absolute_url,
            detail_url=detail_url,
            expenses_url=expenses_url,
            api_url=api_url,
            billable_amount=billable_amount,
            can_sign_expenses=can_sign_expenses,
            code=code,
            created_at=created_at,
            created_at_standard=created_at_standard,
            description_short=description_short,
            description=description,
            id=id,
            is_billed=is_billed,
            is_reimbursed=is_reimbursed,
            is_validated=is_validated,
            is_treated=is_treated,
            is_draft=is_draft,
            orguser=orguser,
            orguser_name=orguser_name,
            payment_date=payment_date,
            project_title=project_title,
            project_sage_id=project_sage_id,
            project=project,
            team=team,
            team_display=team_display,
            team_detail=team_detail,
            reimbursable_amount=reimbursable_amount,
            reimburse_date=reimburse_date,
            total=total,
            pdfs=pdfs,
            pdfs_urls=pdfs_urls,
            is_agency_cost=is_agency_cost,
            has_duplicate_receipt=has_duplicate_receipt,
            sage_id=sage_id,
            accounts=accounts,
            requested_on=requested_on,
            is_signed=is_signed,
            validated_by=validated_by,
            validated_on=validated_on,
            validated_by_display=validated_by_display,
        )

        expense_group_output.additional_properties = d
        return expense_group_output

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
