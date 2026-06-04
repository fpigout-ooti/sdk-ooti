from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invoice_item_output_type import InvoiceItemOutputType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.annex_item import AnnexItem
    from ..models.contract_invoice_item import ContractInvoiceItem
    from ..models.credit_item import CreditItem
    from ..models.expense_item import ExpenseItem
    from ..models.ffne_item import FFNEItem
    from ..models.hours_item import HoursItem
    from ..models.insource_item import InsourceItem
    from ..models.phase_item import PhaseItem


T = TypeVar("T", bound="InvoiceItemOutput")


@_attrs_define
class InvoiceItemOutput:
    """
    Attributes:
        amount (None | str | Unset):
        annex_item (AnnexItem | None | Unset):
        annexes (None | str | Unset):
        api_url (None | str | Unset):
        contract_invoice_item (ContractInvoiceItem | None | Unset):
        credit_item (CreditItem | None | Unset):
        credited_item_amount (float | None | Unset):
        description (None | str | Unset):
        expense_item (ExpenseItem | None | Unset):
        ffne_item (FFNEItem | None | Unset):
        hours_item (HoursItem | None | Unset):
        insource_item (InsourceItem | None | Unset):
        insource_projects (None | str | Unset):
        invoice (int | None | Unset):
        invoice_data (None | str | Unset):
        is_billable (bool | None | Unset):
        is_hidden (bool | None | Unset):
        is_mockup (bool | None | Unset):
        item_type (None | str | Unset):
        modified_at (datetime.datetime | None | Unset):
        order (int | None | Unset):
        past_billed_amount (None | str | Unset):
        phase_item (None | PhaseItem | Unset):
        phases (None | str | Unset):
        pk (int | None | Unset):
        project_roles (None | str | Unset):
        revisions_url (None | str | Unset):
        subtitle (None | str | Unset):
        tax (float | None | Unset):
        tax_code (int | None | Unset):
        tax_codes (None | str | Unset):
        tax_rate (float | None | Unset):
        total (None | str | Unset):
        total_fees (None | str | Unset):
        type_ (InvoiceItemOutputType | Unset): * `1` - Production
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
            * `14` - Sous-total
        update_url (None | str | Unset):
    """

    amount: None | str | Unset = UNSET
    annex_item: AnnexItem | None | Unset = UNSET
    annexes: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    contract_invoice_item: ContractInvoiceItem | None | Unset = UNSET
    credit_item: CreditItem | None | Unset = UNSET
    credited_item_amount: float | None | Unset = UNSET
    description: None | str | Unset = UNSET
    expense_item: ExpenseItem | None | Unset = UNSET
    ffne_item: FFNEItem | None | Unset = UNSET
    hours_item: HoursItem | None | Unset = UNSET
    insource_item: InsourceItem | None | Unset = UNSET
    insource_projects: None | str | Unset = UNSET
    invoice: int | None | Unset = UNSET
    invoice_data: None | str | Unset = UNSET
    is_billable: bool | None | Unset = UNSET
    is_hidden: bool | None | Unset = UNSET
    is_mockup: bool | None | Unset = UNSET
    item_type: None | str | Unset = UNSET
    modified_at: datetime.datetime | None | Unset = UNSET
    order: int | None | Unset = UNSET
    past_billed_amount: None | str | Unset = UNSET
    phase_item: None | PhaseItem | Unset = UNSET
    phases: None | str | Unset = UNSET
    pk: int | None | Unset = UNSET
    project_roles: None | str | Unset = UNSET
    revisions_url: None | str | Unset = UNSET
    subtitle: None | str | Unset = UNSET
    tax: float | None | Unset = UNSET
    tax_code: int | None | Unset = UNSET
    tax_codes: None | str | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    total: None | str | Unset = UNSET
    total_fees: None | str | Unset = UNSET
    type_: InvoiceItemOutputType | Unset = UNSET
    update_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.annex_item import AnnexItem
        from ..models.contract_invoice_item import ContractInvoiceItem
        from ..models.credit_item import CreditItem
        from ..models.expense_item import ExpenseItem
        from ..models.ffne_item import FFNEItem
        from ..models.hours_item import HoursItem
        from ..models.insource_item import InsourceItem
        from ..models.phase_item import PhaseItem

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        annex_item: dict[str, Any] | None | Unset
        if isinstance(self.annex_item, Unset):
            annex_item = UNSET
        elif isinstance(self.annex_item, AnnexItem):
            annex_item = self.annex_item.to_dict()
        else:
            annex_item = self.annex_item

        annexes: None | str | Unset
        if isinstance(self.annexes, Unset):
            annexes = UNSET
        else:
            annexes = self.annexes

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        contract_invoice_item: dict[str, Any] | None | Unset
        if isinstance(self.contract_invoice_item, Unset):
            contract_invoice_item = UNSET
        elif isinstance(self.contract_invoice_item, ContractInvoiceItem):
            contract_invoice_item = self.contract_invoice_item.to_dict()
        else:
            contract_invoice_item = self.contract_invoice_item

        credit_item: dict[str, Any] | None | Unset
        if isinstance(self.credit_item, Unset):
            credit_item = UNSET
        elif isinstance(self.credit_item, CreditItem):
            credit_item = self.credit_item.to_dict()
        else:
            credit_item = self.credit_item

        credited_item_amount: float | None | Unset
        if isinstance(self.credited_item_amount, Unset):
            credited_item_amount = UNSET
        else:
            credited_item_amount = self.credited_item_amount

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        expense_item: dict[str, Any] | None | Unset
        if isinstance(self.expense_item, Unset):
            expense_item = UNSET
        elif isinstance(self.expense_item, ExpenseItem):
            expense_item = self.expense_item.to_dict()
        else:
            expense_item = self.expense_item

        ffne_item: dict[str, Any] | None | Unset
        if isinstance(self.ffne_item, Unset):
            ffne_item = UNSET
        elif isinstance(self.ffne_item, FFNEItem):
            ffne_item = self.ffne_item.to_dict()
        else:
            ffne_item = self.ffne_item

        hours_item: dict[str, Any] | None | Unset
        if isinstance(self.hours_item, Unset):
            hours_item = UNSET
        elif isinstance(self.hours_item, HoursItem):
            hours_item = self.hours_item.to_dict()
        else:
            hours_item = self.hours_item

        insource_item: dict[str, Any] | None | Unset
        if isinstance(self.insource_item, Unset):
            insource_item = UNSET
        elif isinstance(self.insource_item, InsourceItem):
            insource_item = self.insource_item.to_dict()
        else:
            insource_item = self.insource_item

        insource_projects: None | str | Unset
        if isinstance(self.insource_projects, Unset):
            insource_projects = UNSET
        else:
            insource_projects = self.insource_projects

        invoice: int | None | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        else:
            invoice = self.invoice

        invoice_data: None | str | Unset
        if isinstance(self.invoice_data, Unset):
            invoice_data = UNSET
        else:
            invoice_data = self.invoice_data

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

        item_type: None | str | Unset
        if isinstance(self.item_type, Unset):
            item_type = UNSET
        else:
            item_type = self.item_type

        modified_at: None | str | Unset
        if isinstance(self.modified_at, Unset):
            modified_at = UNSET
        elif isinstance(self.modified_at, datetime.datetime):
            modified_at = self.modified_at.isoformat()
        else:
            modified_at = self.modified_at

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        past_billed_amount: None | str | Unset
        if isinstance(self.past_billed_amount, Unset):
            past_billed_amount = UNSET
        else:
            past_billed_amount = self.past_billed_amount

        phase_item: dict[str, Any] | None | Unset
        if isinstance(self.phase_item, Unset):
            phase_item = UNSET
        elif isinstance(self.phase_item, PhaseItem):
            phase_item = self.phase_item.to_dict()
        else:
            phase_item = self.phase_item

        phases: None | str | Unset
        if isinstance(self.phases, Unset):
            phases = UNSET
        else:
            phases = self.phases

        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        project_roles: None | str | Unset
        if isinstance(self.project_roles, Unset):
            project_roles = UNSET
        else:
            project_roles = self.project_roles

        revisions_url: None | str | Unset
        if isinstance(self.revisions_url, Unset):
            revisions_url = UNSET
        else:
            revisions_url = self.revisions_url

        subtitle: None | str | Unset
        if isinstance(self.subtitle, Unset):
            subtitle = UNSET
        else:
            subtitle = self.subtitle

        tax: float | None | Unset
        if isinstance(self.tax, Unset):
            tax = UNSET
        else:
            tax = self.tax

        tax_code: int | None | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

        tax_codes: None | str | Unset
        if isinstance(self.tax_codes, Unset):
            tax_codes = UNSET
        else:
            tax_codes = self.tax_codes

        tax_rate: float | None | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

        total: None | str | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        total_fees: None | str | Unset
        if isinstance(self.total_fees, Unset):
            total_fees = UNSET
        else:
            total_fees = self.total_fees

        type_: int | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        update_url: None | str | Unset
        if isinstance(self.update_url, Unset):
            update_url = UNSET
        else:
            update_url = self.update_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if annex_item is not UNSET:
            field_dict["annex_item"] = annex_item
        if annexes is not UNSET:
            field_dict["annexes"] = annexes
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if contract_invoice_item is not UNSET:
            field_dict["contract_invoice_item"] = contract_invoice_item
        if credit_item is not UNSET:
            field_dict["credit_item"] = credit_item
        if credited_item_amount is not UNSET:
            field_dict["credited_item_amount"] = credited_item_amount
        if description is not UNSET:
            field_dict["description"] = description
        if expense_item is not UNSET:
            field_dict["expense_item"] = expense_item
        if ffne_item is not UNSET:
            field_dict["ffne_item"] = ffne_item
        if hours_item is not UNSET:
            field_dict["hours_item"] = hours_item
        if insource_item is not UNSET:
            field_dict["insource_item"] = insource_item
        if insource_projects is not UNSET:
            field_dict["insource_projects"] = insource_projects
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if invoice_data is not UNSET:
            field_dict["invoice_data"] = invoice_data
        if is_billable is not UNSET:
            field_dict["is_billable"] = is_billable
        if is_hidden is not UNSET:
            field_dict["is_hidden"] = is_hidden
        if is_mockup is not UNSET:
            field_dict["is_mockup"] = is_mockup
        if item_type is not UNSET:
            field_dict["item_type"] = item_type
        if modified_at is not UNSET:
            field_dict["modified_at"] = modified_at
        if order is not UNSET:
            field_dict["order"] = order
        if past_billed_amount is not UNSET:
            field_dict["past_billed_amount"] = past_billed_amount
        if phase_item is not UNSET:
            field_dict["phase_item"] = phase_item
        if phases is not UNSET:
            field_dict["phases"] = phases
        if pk is not UNSET:
            field_dict["pk"] = pk
        if project_roles is not UNSET:
            field_dict["project_roles"] = project_roles
        if revisions_url is not UNSET:
            field_dict["revisions_url"] = revisions_url
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if tax is not UNSET:
            field_dict["tax"] = tax
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if total is not UNSET:
            field_dict["total"] = total
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees
        if type_ is not UNSET:
            field_dict["type"] = type_
        if update_url is not UNSET:
            field_dict["update_url"] = update_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.annex_item import AnnexItem
        from ..models.contract_invoice_item import ContractInvoiceItem
        from ..models.credit_item import CreditItem
        from ..models.expense_item import ExpenseItem
        from ..models.ffne_item import FFNEItem
        from ..models.hours_item import HoursItem
        from ..models.insource_item import InsourceItem
        from ..models.phase_item import PhaseItem

        d = dict(src_dict)

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_annex_item(data: object) -> AnnexItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                annex_item_type_1 = AnnexItem.from_dict(data)

                return annex_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AnnexItem | None | Unset, data)

        annex_item = _parse_annex_item(d.pop("annex_item", UNSET))

        def _parse_annexes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        annexes = _parse_annexes(d.pop("annexes", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_contract_invoice_item(data: object) -> ContractInvoiceItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                contract_invoice_item_type_1 = ContractInvoiceItem.from_dict(data)

                return contract_invoice_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContractInvoiceItem | None | Unset, data)

        contract_invoice_item = _parse_contract_invoice_item(d.pop("contract_invoice_item", UNSET))

        def _parse_credit_item(data: object) -> CreditItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credit_item_type_1 = CreditItem.from_dict(data)

                return credit_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreditItem | None | Unset, data)

        credit_item = _parse_credit_item(d.pop("credit_item", UNSET))

        def _parse_credited_item_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        credited_item_amount = _parse_credited_item_amount(d.pop("credited_item_amount", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_expense_item(data: object) -> ExpenseItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expense_item_type_1 = ExpenseItem.from_dict(data)

                return expense_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExpenseItem | None | Unset, data)

        expense_item = _parse_expense_item(d.pop("expense_item", UNSET))

        def _parse_ffne_item(data: object) -> FFNEItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ffne_item_type_1 = FFNEItem.from_dict(data)

                return ffne_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FFNEItem | None | Unset, data)

        ffne_item = _parse_ffne_item(d.pop("ffne_item", UNSET))

        def _parse_hours_item(data: object) -> HoursItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                hours_item_type_1 = HoursItem.from_dict(data)

                return hours_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HoursItem | None | Unset, data)

        hours_item = _parse_hours_item(d.pop("hours_item", UNSET))

        def _parse_insource_item(data: object) -> InsourceItem | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                insource_item_type_1 = InsourceItem.from_dict(data)

                return insource_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InsourceItem | None | Unset, data)

        insource_item = _parse_insource_item(d.pop("insource_item", UNSET))

        def _parse_insource_projects(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        insource_projects = _parse_insource_projects(d.pop("insource_projects", UNSET))

        def _parse_invoice(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice = _parse_invoice(d.pop("invoice", UNSET))

        def _parse_invoice_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_data = _parse_invoice_data(d.pop("invoice_data", UNSET))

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

        def _parse_item_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        item_type = _parse_item_type(d.pop("item_type", UNSET))

        def _parse_modified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modified_at_type_0 = datetime.datetime.fromisoformat(data)

                return modified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        modified_at = _parse_modified_at(d.pop("modified_at", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_past_billed_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        past_billed_amount = _parse_past_billed_amount(d.pop("past_billed_amount", UNSET))

        def _parse_phase_item(data: object) -> None | PhaseItem | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                phase_item_type_1 = PhaseItem.from_dict(data)

                return phase_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PhaseItem | Unset, data)

        phase_item = _parse_phase_item(d.pop("phase_item", UNSET))

        def _parse_phases(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phases = _parse_phases(d.pop("phases", UNSET))

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_project_roles(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_roles = _parse_project_roles(d.pop("project_roles", UNSET))

        def _parse_revisions_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revisions_url = _parse_revisions_url(d.pop("revisions_url", UNSET))

        def _parse_subtitle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtitle = _parse_subtitle(d.pop("subtitle", UNSET))

        def _parse_tax(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax = _parse_tax(d.pop("tax", UNSET))

        def _parse_tax_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tax_code = _parse_tax_code(d.pop("tax_code", UNSET))

        def _parse_tax_codes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_codes = _parse_tax_codes(d.pop("tax_codes", UNSET))

        def _parse_tax_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("tax_rate", UNSET))

        def _parse_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total = _parse_total(d.pop("total", UNSET))

        def _parse_total_fees(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_fees = _parse_total_fees(d.pop("total_fees", UNSET))

        _type_ = d.pop("type", UNSET)
        type_: InvoiceItemOutputType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = InvoiceItemOutputType(_type_)

        def _parse_update_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_url = _parse_update_url(d.pop("update_url", UNSET))

        invoice_item_output = cls(
            amount=amount,
            annex_item=annex_item,
            annexes=annexes,
            api_url=api_url,
            contract_invoice_item=contract_invoice_item,
            credit_item=credit_item,
            credited_item_amount=credited_item_amount,
            description=description,
            expense_item=expense_item,
            ffne_item=ffne_item,
            hours_item=hours_item,
            insource_item=insource_item,
            insource_projects=insource_projects,
            invoice=invoice,
            invoice_data=invoice_data,
            is_billable=is_billable,
            is_hidden=is_hidden,
            is_mockup=is_mockup,
            item_type=item_type,
            modified_at=modified_at,
            order=order,
            past_billed_amount=past_billed_amount,
            phase_item=phase_item,
            phases=phases,
            pk=pk,
            project_roles=project_roles,
            revisions_url=revisions_url,
            subtitle=subtitle,
            tax=tax,
            tax_code=tax_code,
            tax_codes=tax_codes,
            tax_rate=tax_rate,
            total=total,
            total_fees=total_fees,
            type_=type_,
            update_url=update_url,
        )

        invoice_item_output.additional_properties = d
        return invoice_item_output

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
