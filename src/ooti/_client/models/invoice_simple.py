from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invoice_simple_billing_option_type_1 import InvoiceSimpleBillingOptionType1
from ..models.invoice_simple_billing_option_type_2_type_1 import (
    InvoiceSimpleBillingOptionType2Type1,
)
from ..models.invoice_simple_billing_option_type_3_type_1 import (
    InvoiceSimpleBillingOptionType3Type1,
)
from ..models.invoice_simple_language_type_1 import InvoiceSimpleLanguageType1
from ..models.invoice_simple_language_type_2_type_1 import InvoiceSimpleLanguageType2Type1
from ..models.invoice_simple_language_type_3_type_1 import InvoiceSimpleLanguageType3Type1
from ..models.invoice_simple_status import InvoiceSimpleStatus
from ..models.invoice_simple_type import InvoiceSimpleType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_simple_accounts_type_0 import InvoiceSimpleAccountsType0
    from ..models.tax_code_nested import TaxCodeNested


T = TypeVar("T", bound="InvoiceSimple")


@_attrs_define
class InvoiceSimple:
    """executes only invoices_api:list requests

    Attributes:
        absolute_url (None | str | Unset):
        accounts (InvoiceSimpleAccountsType0 | None | Unset): Return accounting export values for this invoice.
            Should be replaced by InvoiceAccountSelectors, but after discussing it with the team,
                we decided to keep this logic here due to the possible breaking implications.
        additional_text (None | str | Unset):
        balance_adjustment (float | None | Unset):
        amount (float | None | Unset):
        amount_ref (float | None | Unset):
        amount_with_rounding (None | str | Unset):
        api_url (None | str | Unset):
        approvals_count (None | str | Unset):
        approvers (list[int | None] | None | Unset):
        approver_settings (None | str | Unset):
        balance (float | None | Unset):
        balance_ref (float | None | Unset):
        bank (int | None | Unset):
        bank_display (None | str | Unset):
        base_currency (None | str | Unset):
        base_currency_name (None | str | Unset):
        base_currency_symbol (None | str | Unset):
        billing_option (InvoiceSimpleBillingOptionType1 | InvoiceSimpleBillingOptionType2Type1 |
            InvoiceSimpleBillingOptionType3Type1 | None | Unset): * `9` - 7 jours
            * `13` - 8 jours
            * `11` - 10 jours
            * `8` - 15 jours
            * `14` - 21 jours
            * `1` - 30 jours
            * `12` - 40 jours
            * `2` - 45 jours
            * `10` - 50 jours
            * `3` - 60 jours
            * `4` - 75 jours
            * `5` - 90 jours
            * `6` - Fin du mois prochain
            * `7` - Paiement à réception
            * `15` - 45 jours, fin de mois
            * `16` - Fin du mois en cours
            * `17` - 30 jours fin de mois, le 10
            * `18` - 30 jours fin de mois
            * `19` - 30 jours, le 10
            * `20` - 1 an
            * `21` - Fin du mois + 45 jours
        billing_option_display (None | str | Unset):
        can_send_email (bool | None | Unset):
        city (None | str | Unset):
        client (int | None | Unset):
        client_address (None | str | Unset):
        client_currency (int | None | Unset):
        client_currency_name (None | str | Unset):
        client_currency_symbol (None | str | Unset):
        client_name (None | str | Unset):
        code (None | str | Unset):
        credit_note (None | str | Unset):
        credit_note_absolute_url (None | str | Unset):
        credit_note_url (None | str | Unset):
        currency_rate (float | None | Unset):
        custom_fields (None | str | Unset):
        date_validated (datetime.date | None | Unset):
        delivery_address (None | str | Unset):
        detail_url (None | str | Unset):
        due_date (None | str | Unset):
        email_logs (None | str | Unset):
        followup_due (None | str | Unset):
        font_size (int | None | Unset):
        group (int | None | Unset):
        has_payments (None | str | Unset):
        import_date (datetime.date | None | Unset):
        insource_team (int | None | Unset):
        insource_team_display (None | str | Unset):
        invoice_date (datetime.date | None | Unset):
        invoice_email_cc (None | str | Unset):
        invoice_email_bcc (None | str | Unset):
        invoice_email_subject (None | str | Unset):
        invoice_email_to (None | str | Unset):
        invoice_followups (list[int | None] | None | Unset):
        is_approved (None | str | Unset):
        is_archived (bool | None | Unset):
        is_closed (bool | None | Unset):
        is_imported (bool | None | Unset):
        is_paid (bool | None | Unset):
        is_scheduled (bool | None | Unset):
        is_sent (bool | None | Unset):
        is_valid (bool | None | Unset):
        items_url (None | str | Unset):
        language (InvoiceSimpleLanguageType1 | InvoiceSimpleLanguageType2Type1 | InvoiceSimpleLanguageType3Type1 | None
            | Unset): * `fr` - Français
            * `en` - Anglais
            * `it` - Italien
            * `es` - Espagnol
            * `pt` - Portugais
            * `nl` - Hollandais
            * `de` - Allemand
            * `pt-BR` - Portuguese (Brazil)
        mission (None | str | Unset):
        not_sent_notes (None | str | Unset):
        number (None | str | Unset):
        org (None | str | Unset):
        past_due_days (None | str | Unset):
        payable_rounding_amount (None | str | Unset): Ajustement d'arrondi Factur-X (BT-114), limité à ±2 centimes
        payment_date (datetime.date | None | Unset):
        pdf_is_up_to_date (None | str | Unset):
        period_end_date (datetime.date | None | Unset):
        period_start_date (datetime.date | None | Unset):
        pk (int | None | Unset):
        project (int | None | Unset):
        project_business_title (None | str | Unset):
        project_display (None | str | Unset):
        project_sage_id (None | str | Unset):
        project_tax_rate (None | str | Unset):
        purchase_order (None | str | Unset):
        quickbooks_id (None | str | Unset):
        references (None | str | Unset):
        revision_annex_contract_context (None | str | Unset):
        revision_settings_context (None | str | Unset):
        sage_id (None | str | Unset):
        send_on_date (datetime.date | None | Unset):
        send_on_time (None | str | Unset):
        show_contractor_invoicing_table (bool | None | Unset):
        show_invoice_history (bool | None | Unset):
        show_payments (bool | None | Unset):
        siren (None | str | Unset):
        siret (None | str | Unset):
        status (InvoiceSimpleStatus | Unset): * `not_valid_auto` - Brouillon généré
            * `not_valid` - Brouillon
            * `late` - En retard
            * `partial` - Partiel
            * `not_paid` - Non réglé
            * `paid` - Payé
            * `closed` - Reglées
            * `not_sent` - Pas envoyé
            * `litigious` - Litigieux
            * `canceled` - Annulé
            * `archived` - Archivé
            * `partially_canceled` - Partially canceled
        status_display (None | str | Unset):
        styleguide (int | None | Unset):
        subtotal (float | None | Unset):
        subtotal_ref (float | None | Unset):
        sync_data (Any | Unset):
        sync_date (datetime.datetime | None | Unset):
        tax (None | str | Unset):
        tax_codes (list[None | TaxCodeNested] | None | Unset):
        tax_enabled (bool | None | Unset):
        tax_rate (float | None | Unset):
        team (int | None | Unset):
        team_display (None | str | Unset):
        type_ (InvoiceSimpleType | Unset): * `12` - Production - Mandat
            * `5` - Acompte
            * `1` - Production
            * `4` - Autre
            * `2` - Notes de Frais
            * `3` - FF&E
            * `6` - Insourcing projet
            * `8` - Insourcing
            * `7` - Heures
            * `9` - Avoir
            * `10` - Importé
        type_display (None | str | Unset):
        comments_count (None | str | Unset):
        zip_code (None | str | Unset):
        related_credit_notes (None | str | Unset):
        related_invoice (None | str | Unset):
        related_payments (None | str | Unset):
    """

    absolute_url: None | str | Unset = UNSET
    accounts: InvoiceSimpleAccountsType0 | None | Unset = UNSET
    additional_text: None | str | Unset = UNSET
    balance_adjustment: float | None | Unset = UNSET
    amount: float | None | Unset = UNSET
    amount_ref: float | None | Unset = UNSET
    amount_with_rounding: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    approvals_count: None | str | Unset = UNSET
    approvers: list[int | None] | None | Unset = UNSET
    approver_settings: None | str | Unset = UNSET
    balance: float | None | Unset = UNSET
    balance_ref: float | None | Unset = UNSET
    bank: int | None | Unset = UNSET
    bank_display: None | str | Unset = UNSET
    base_currency: None | str | Unset = UNSET
    base_currency_name: None | str | Unset = UNSET
    base_currency_symbol: None | str | Unset = UNSET
    billing_option: (
        InvoiceSimpleBillingOptionType1
        | InvoiceSimpleBillingOptionType2Type1
        | InvoiceSimpleBillingOptionType3Type1
        | None
        | Unset
    ) = UNSET
    billing_option_display: None | str | Unset = UNSET
    can_send_email: bool | None | Unset = UNSET
    city: None | str | Unset = UNSET
    client: int | None | Unset = UNSET
    client_address: None | str | Unset = UNSET
    client_currency: int | None | Unset = UNSET
    client_currency_name: None | str | Unset = UNSET
    client_currency_symbol: None | str | Unset = UNSET
    client_name: None | str | Unset = UNSET
    code: None | str | Unset = UNSET
    credit_note: None | str | Unset = UNSET
    credit_note_absolute_url: None | str | Unset = UNSET
    credit_note_url: None | str | Unset = UNSET
    currency_rate: float | None | Unset = UNSET
    custom_fields: None | str | Unset = UNSET
    date_validated: datetime.date | None | Unset = UNSET
    delivery_address: None | str | Unset = UNSET
    detail_url: None | str | Unset = UNSET
    due_date: None | str | Unset = UNSET
    email_logs: None | str | Unset = UNSET
    followup_due: None | str | Unset = UNSET
    font_size: int | None | Unset = UNSET
    group: int | None | Unset = UNSET
    has_payments: None | str | Unset = UNSET
    import_date: datetime.date | None | Unset = UNSET
    insource_team: int | None | Unset = UNSET
    insource_team_display: None | str | Unset = UNSET
    invoice_date: datetime.date | None | Unset = UNSET
    invoice_email_cc: None | str | Unset = UNSET
    invoice_email_bcc: None | str | Unset = UNSET
    invoice_email_subject: None | str | Unset = UNSET
    invoice_email_to: None | str | Unset = UNSET
    invoice_followups: list[int | None] | None | Unset = UNSET
    is_approved: None | str | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    is_closed: bool | None | Unset = UNSET
    is_imported: bool | None | Unset = UNSET
    is_paid: bool | None | Unset = UNSET
    is_scheduled: bool | None | Unset = UNSET
    is_sent: bool | None | Unset = UNSET
    is_valid: bool | None | Unset = UNSET
    items_url: None | str | Unset = UNSET
    language: (
        InvoiceSimpleLanguageType1
        | InvoiceSimpleLanguageType2Type1
        | InvoiceSimpleLanguageType3Type1
        | None
        | Unset
    ) = UNSET
    mission: None | str | Unset = UNSET
    not_sent_notes: None | str | Unset = UNSET
    number: None | str | Unset = UNSET
    org: None | str | Unset = UNSET
    past_due_days: None | str | Unset = UNSET
    payable_rounding_amount: None | str | Unset = UNSET
    payment_date: datetime.date | None | Unset = UNSET
    pdf_is_up_to_date: None | str | Unset = UNSET
    period_end_date: datetime.date | None | Unset = UNSET
    period_start_date: datetime.date | None | Unset = UNSET
    pk: int | None | Unset = UNSET
    project: int | None | Unset = UNSET
    project_business_title: None | str | Unset = UNSET
    project_display: None | str | Unset = UNSET
    project_sage_id: None | str | Unset = UNSET
    project_tax_rate: None | str | Unset = UNSET
    purchase_order: None | str | Unset = UNSET
    quickbooks_id: None | str | Unset = UNSET
    references: None | str | Unset = UNSET
    revision_annex_contract_context: None | str | Unset = UNSET
    revision_settings_context: None | str | Unset = UNSET
    sage_id: None | str | Unset = UNSET
    send_on_date: datetime.date | None | Unset = UNSET
    send_on_time: None | str | Unset = UNSET
    show_contractor_invoicing_table: bool | None | Unset = UNSET
    show_invoice_history: bool | None | Unset = UNSET
    show_payments: bool | None | Unset = UNSET
    siren: None | str | Unset = UNSET
    siret: None | str | Unset = UNSET
    status: InvoiceSimpleStatus | Unset = UNSET
    status_display: None | str | Unset = UNSET
    styleguide: int | None | Unset = UNSET
    subtotal: float | None | Unset = UNSET
    subtotal_ref: float | None | Unset = UNSET
    sync_data: Any | Unset = UNSET
    sync_date: datetime.datetime | None | Unset = UNSET
    tax: None | str | Unset = UNSET
    tax_codes: list[None | TaxCodeNested] | None | Unset = UNSET
    tax_enabled: bool | None | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    team: int | None | Unset = UNSET
    team_display: None | str | Unset = UNSET
    type_: InvoiceSimpleType | Unset = UNSET
    type_display: None | str | Unset = UNSET
    comments_count: None | str | Unset = UNSET
    zip_code: None | str | Unset = UNSET
    related_credit_notes: None | str | Unset = UNSET
    related_invoice: None | str | Unset = UNSET
    related_payments: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.invoice_simple_accounts_type_0 import InvoiceSimpleAccountsType0
        from ..models.tax_code_nested import TaxCodeNested

        absolute_url: None | str | Unset
        if isinstance(self.absolute_url, Unset):
            absolute_url = UNSET
        else:
            absolute_url = self.absolute_url

        accounts: dict[str, Any] | None | Unset
        if isinstance(self.accounts, Unset):
            accounts = UNSET
        elif isinstance(self.accounts, InvoiceSimpleAccountsType0):
            accounts = self.accounts.to_dict()
        else:
            accounts = self.accounts

        additional_text: None | str | Unset
        if isinstance(self.additional_text, Unset):
            additional_text = UNSET
        else:
            additional_text = self.additional_text

        balance_adjustment: float | None | Unset
        if isinstance(self.balance_adjustment, Unset):
            balance_adjustment = UNSET
        else:
            balance_adjustment = self.balance_adjustment

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        amount_ref: float | None | Unset
        if isinstance(self.amount_ref, Unset):
            amount_ref = UNSET
        else:
            amount_ref = self.amount_ref

        amount_with_rounding: None | str | Unset
        if isinstance(self.amount_with_rounding, Unset):
            amount_with_rounding = UNSET
        else:
            amount_with_rounding = self.amount_with_rounding

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        approvals_count: None | str | Unset
        if isinstance(self.approvals_count, Unset):
            approvals_count = UNSET
        else:
            approvals_count = self.approvals_count

        approvers: list[int | None] | None | Unset
        if isinstance(self.approvers, Unset):
            approvers = UNSET
        elif isinstance(self.approvers, list):
            approvers = []
            for approvers_type_0_item_data in self.approvers:
                approvers_type_0_item: int | None
                approvers_type_0_item = approvers_type_0_item_data
                approvers.append(approvers_type_0_item)

        else:
            approvers = self.approvers

        approver_settings: None | str | Unset
        if isinstance(self.approver_settings, Unset):
            approver_settings = UNSET
        else:
            approver_settings = self.approver_settings

        balance: float | None | Unset
        if isinstance(self.balance, Unset):
            balance = UNSET
        else:
            balance = self.balance

        balance_ref: float | None | Unset
        if isinstance(self.balance_ref, Unset):
            balance_ref = UNSET
        else:
            balance_ref = self.balance_ref

        bank: int | None | Unset
        if isinstance(self.bank, Unset):
            bank = UNSET
        else:
            bank = self.bank

        bank_display: None | str | Unset
        if isinstance(self.bank_display, Unset):
            bank_display = UNSET
        else:
            bank_display = self.bank_display

        base_currency: None | str | Unset
        if isinstance(self.base_currency, Unset):
            base_currency = UNSET
        else:
            base_currency = self.base_currency

        base_currency_name: None | str | Unset
        if isinstance(self.base_currency_name, Unset):
            base_currency_name = UNSET
        else:
            base_currency_name = self.base_currency_name

        base_currency_symbol: None | str | Unset
        if isinstance(self.base_currency_symbol, Unset):
            base_currency_symbol = UNSET
        else:
            base_currency_symbol = self.base_currency_symbol

        billing_option: int | None | Unset
        if isinstance(self.billing_option, Unset):
            billing_option = UNSET
        elif (
            isinstance(self.billing_option, InvoiceSimpleBillingOptionType1)
            or isinstance(self.billing_option, InvoiceSimpleBillingOptionType2Type1)
            or isinstance(self.billing_option, InvoiceSimpleBillingOptionType3Type1)
        ):
            billing_option = self.billing_option.value
        else:
            billing_option = self.billing_option

        billing_option_display: None | str | Unset
        if isinstance(self.billing_option_display, Unset):
            billing_option_display = UNSET
        else:
            billing_option_display = self.billing_option_display

        can_send_email: bool | None | Unset
        if isinstance(self.can_send_email, Unset):
            can_send_email = UNSET
        else:
            can_send_email = self.can_send_email

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        client: int | None | Unset
        if isinstance(self.client, Unset):
            client = UNSET
        else:
            client = self.client

        client_address: None | str | Unset
        if isinstance(self.client_address, Unset):
            client_address = UNSET
        else:
            client_address = self.client_address

        client_currency: int | None | Unset
        if isinstance(self.client_currency, Unset):
            client_currency = UNSET
        else:
            client_currency = self.client_currency

        client_currency_name: None | str | Unset
        if isinstance(self.client_currency_name, Unset):
            client_currency_name = UNSET
        else:
            client_currency_name = self.client_currency_name

        client_currency_symbol: None | str | Unset
        if isinstance(self.client_currency_symbol, Unset):
            client_currency_symbol = UNSET
        else:
            client_currency_symbol = self.client_currency_symbol

        client_name: None | str | Unset
        if isinstance(self.client_name, Unset):
            client_name = UNSET
        else:
            client_name = self.client_name

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        credit_note: None | str | Unset
        if isinstance(self.credit_note, Unset):
            credit_note = UNSET
        else:
            credit_note = self.credit_note

        credit_note_absolute_url: None | str | Unset
        if isinstance(self.credit_note_absolute_url, Unset):
            credit_note_absolute_url = UNSET
        else:
            credit_note_absolute_url = self.credit_note_absolute_url

        credit_note_url: None | str | Unset
        if isinstance(self.credit_note_url, Unset):
            credit_note_url = UNSET
        else:
            credit_note_url = self.credit_note_url

        currency_rate: float | None | Unset
        if isinstance(self.currency_rate, Unset):
            currency_rate = UNSET
        else:
            currency_rate = self.currency_rate

        custom_fields: None | str | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = self.custom_fields

        date_validated: None | str | Unset
        if isinstance(self.date_validated, Unset):
            date_validated = UNSET
        elif isinstance(self.date_validated, datetime.date):
            date_validated = self.date_validated.isoformat()
        else:
            date_validated = self.date_validated

        delivery_address: None | str | Unset
        if isinstance(self.delivery_address, Unset):
            delivery_address = UNSET
        else:
            delivery_address = self.delivery_address

        detail_url: None | str | Unset
        if isinstance(self.detail_url, Unset):
            detail_url = UNSET
        else:
            detail_url = self.detail_url

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        else:
            due_date = self.due_date

        email_logs: None | str | Unset
        if isinstance(self.email_logs, Unset):
            email_logs = UNSET
        else:
            email_logs = self.email_logs

        followup_due: None | str | Unset
        if isinstance(self.followup_due, Unset):
            followup_due = UNSET
        else:
            followup_due = self.followup_due

        font_size: int | None | Unset
        if isinstance(self.font_size, Unset):
            font_size = UNSET
        else:
            font_size = self.font_size

        group: int | None | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        has_payments: None | str | Unset
        if isinstance(self.has_payments, Unset):
            has_payments = UNSET
        else:
            has_payments = self.has_payments

        import_date: None | str | Unset
        if isinstance(self.import_date, Unset):
            import_date = UNSET
        elif isinstance(self.import_date, datetime.date):
            import_date = self.import_date.isoformat()
        else:
            import_date = self.import_date

        insource_team: int | None | Unset
        if isinstance(self.insource_team, Unset):
            insource_team = UNSET
        else:
            insource_team = self.insource_team

        insource_team_display: None | str | Unset
        if isinstance(self.insource_team_display, Unset):
            insource_team_display = UNSET
        else:
            insource_team_display = self.insource_team_display

        invoice_date: None | str | Unset
        if isinstance(self.invoice_date, Unset):
            invoice_date = UNSET
        elif isinstance(self.invoice_date, datetime.date):
            invoice_date = self.invoice_date.isoformat()
        else:
            invoice_date = self.invoice_date

        invoice_email_cc: None | str | Unset
        if isinstance(self.invoice_email_cc, Unset):
            invoice_email_cc = UNSET
        else:
            invoice_email_cc = self.invoice_email_cc

        invoice_email_bcc: None | str | Unset
        if isinstance(self.invoice_email_bcc, Unset):
            invoice_email_bcc = UNSET
        else:
            invoice_email_bcc = self.invoice_email_bcc

        invoice_email_subject: None | str | Unset
        if isinstance(self.invoice_email_subject, Unset):
            invoice_email_subject = UNSET
        else:
            invoice_email_subject = self.invoice_email_subject

        invoice_email_to: None | str | Unset
        if isinstance(self.invoice_email_to, Unset):
            invoice_email_to = UNSET
        else:
            invoice_email_to = self.invoice_email_to

        invoice_followups: list[int | None] | None | Unset
        if isinstance(self.invoice_followups, Unset):
            invoice_followups = UNSET
        elif isinstance(self.invoice_followups, list):
            invoice_followups = []
            for invoice_followups_type_0_item_data in self.invoice_followups:
                invoice_followups_type_0_item: int | None
                invoice_followups_type_0_item = invoice_followups_type_0_item_data
                invoice_followups.append(invoice_followups_type_0_item)

        else:
            invoice_followups = self.invoice_followups

        is_approved: None | str | Unset
        if isinstance(self.is_approved, Unset):
            is_approved = UNSET
        else:
            is_approved = self.is_approved

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        is_closed: bool | None | Unset
        if isinstance(self.is_closed, Unset):
            is_closed = UNSET
        else:
            is_closed = self.is_closed

        is_imported: bool | None | Unset
        if isinstance(self.is_imported, Unset):
            is_imported = UNSET
        else:
            is_imported = self.is_imported

        is_paid: bool | None | Unset
        if isinstance(self.is_paid, Unset):
            is_paid = UNSET
        else:
            is_paid = self.is_paid

        is_scheduled: bool | None | Unset
        if isinstance(self.is_scheduled, Unset):
            is_scheduled = UNSET
        else:
            is_scheduled = self.is_scheduled

        is_sent: bool | None | Unset
        if isinstance(self.is_sent, Unset):
            is_sent = UNSET
        else:
            is_sent = self.is_sent

        is_valid: bool | None | Unset
        if isinstance(self.is_valid, Unset):
            is_valid = UNSET
        else:
            is_valid = self.is_valid

        items_url: None | str | Unset
        if isinstance(self.items_url, Unset):
            items_url = UNSET
        else:
            items_url = self.items_url

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        elif (
            isinstance(self.language, InvoiceSimpleLanguageType1)
            or isinstance(self.language, InvoiceSimpleLanguageType2Type1)
            or isinstance(self.language, InvoiceSimpleLanguageType3Type1)
        ):
            language = self.language.value
        else:
            language = self.language

        mission: None | str | Unset
        if isinstance(self.mission, Unset):
            mission = UNSET
        else:
            mission = self.mission

        not_sent_notes: None | str | Unset
        if isinstance(self.not_sent_notes, Unset):
            not_sent_notes = UNSET
        else:
            not_sent_notes = self.not_sent_notes

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        org: None | str | Unset
        if isinstance(self.org, Unset):
            org = UNSET
        else:
            org = self.org

        past_due_days: None | str | Unset
        if isinstance(self.past_due_days, Unset):
            past_due_days = UNSET
        else:
            past_due_days = self.past_due_days

        payable_rounding_amount: None | str | Unset
        if isinstance(self.payable_rounding_amount, Unset):
            payable_rounding_amount = UNSET
        else:
            payable_rounding_amount = self.payable_rounding_amount

        payment_date: None | str | Unset
        if isinstance(self.payment_date, Unset):
            payment_date = UNSET
        elif isinstance(self.payment_date, datetime.date):
            payment_date = self.payment_date.isoformat()
        else:
            payment_date = self.payment_date

        pdf_is_up_to_date: None | str | Unset
        if isinstance(self.pdf_is_up_to_date, Unset):
            pdf_is_up_to_date = UNSET
        else:
            pdf_is_up_to_date = self.pdf_is_up_to_date

        period_end_date: None | str | Unset
        if isinstance(self.period_end_date, Unset):
            period_end_date = UNSET
        elif isinstance(self.period_end_date, datetime.date):
            period_end_date = self.period_end_date.isoformat()
        else:
            period_end_date = self.period_end_date

        period_start_date: None | str | Unset
        if isinstance(self.period_start_date, Unset):
            period_start_date = UNSET
        elif isinstance(self.period_start_date, datetime.date):
            period_start_date = self.period_start_date.isoformat()
        else:
            period_start_date = self.period_start_date

        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        project_business_title: None | str | Unset
        if isinstance(self.project_business_title, Unset):
            project_business_title = UNSET
        else:
            project_business_title = self.project_business_title

        project_display: None | str | Unset
        if isinstance(self.project_display, Unset):
            project_display = UNSET
        else:
            project_display = self.project_display

        project_sage_id: None | str | Unset
        if isinstance(self.project_sage_id, Unset):
            project_sage_id = UNSET
        else:
            project_sage_id = self.project_sage_id

        project_tax_rate: None | str | Unset
        if isinstance(self.project_tax_rate, Unset):
            project_tax_rate = UNSET
        else:
            project_tax_rate = self.project_tax_rate

        purchase_order: None | str | Unset
        if isinstance(self.purchase_order, Unset):
            purchase_order = UNSET
        else:
            purchase_order = self.purchase_order

        quickbooks_id: None | str | Unset
        if isinstance(self.quickbooks_id, Unset):
            quickbooks_id = UNSET
        else:
            quickbooks_id = self.quickbooks_id

        references: None | str | Unset
        if isinstance(self.references, Unset):
            references = UNSET
        else:
            references = self.references

        revision_annex_contract_context: None | str | Unset
        if isinstance(self.revision_annex_contract_context, Unset):
            revision_annex_contract_context = UNSET
        else:
            revision_annex_contract_context = self.revision_annex_contract_context

        revision_settings_context: None | str | Unset
        if isinstance(self.revision_settings_context, Unset):
            revision_settings_context = UNSET
        else:
            revision_settings_context = self.revision_settings_context

        sage_id: None | str | Unset
        if isinstance(self.sage_id, Unset):
            sage_id = UNSET
        else:
            sage_id = self.sage_id

        send_on_date: None | str | Unset
        if isinstance(self.send_on_date, Unset):
            send_on_date = UNSET
        elif isinstance(self.send_on_date, datetime.date):
            send_on_date = self.send_on_date.isoformat()
        else:
            send_on_date = self.send_on_date

        send_on_time: None | str | Unset
        if isinstance(self.send_on_time, Unset):
            send_on_time = UNSET
        else:
            send_on_time = self.send_on_time

        show_contractor_invoicing_table: bool | None | Unset
        if isinstance(self.show_contractor_invoicing_table, Unset):
            show_contractor_invoicing_table = UNSET
        else:
            show_contractor_invoicing_table = self.show_contractor_invoicing_table

        show_invoice_history: bool | None | Unset
        if isinstance(self.show_invoice_history, Unset):
            show_invoice_history = UNSET
        else:
            show_invoice_history = self.show_invoice_history

        show_payments: bool | None | Unset
        if isinstance(self.show_payments, Unset):
            show_payments = UNSET
        else:
            show_payments = self.show_payments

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

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        status_display: None | str | Unset
        if isinstance(self.status_display, Unset):
            status_display = UNSET
        else:
            status_display = self.status_display

        styleguide: int | None | Unset
        if isinstance(self.styleguide, Unset):
            styleguide = UNSET
        else:
            styleguide = self.styleguide

        subtotal: float | None | Unset
        if isinstance(self.subtotal, Unset):
            subtotal = UNSET
        else:
            subtotal = self.subtotal

        subtotal_ref: float | None | Unset
        if isinstance(self.subtotal_ref, Unset):
            subtotal_ref = UNSET
        else:
            subtotal_ref = self.subtotal_ref

        sync_data = self.sync_data

        sync_date: None | str | Unset
        if isinstance(self.sync_date, Unset):
            sync_date = UNSET
        elif isinstance(self.sync_date, datetime.datetime):
            sync_date = self.sync_date.isoformat()
        else:
            sync_date = self.sync_date

        tax: None | str | Unset
        if isinstance(self.tax, Unset):
            tax = UNSET
        else:
            tax = self.tax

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

        tax_enabled: bool | None | Unset
        if isinstance(self.tax_enabled, Unset):
            tax_enabled = UNSET
        else:
            tax_enabled = self.tax_enabled

        tax_rate: float | None | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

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

        type_: int | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        type_display: None | str | Unset
        if isinstance(self.type_display, Unset):
            type_display = UNSET
        else:
            type_display = self.type_display

        comments_count: None | str | Unset
        if isinstance(self.comments_count, Unset):
            comments_count = UNSET
        else:
            comments_count = self.comments_count

        zip_code: None | str | Unset
        if isinstance(self.zip_code, Unset):
            zip_code = UNSET
        else:
            zip_code = self.zip_code

        related_credit_notes: None | str | Unset
        if isinstance(self.related_credit_notes, Unset):
            related_credit_notes = UNSET
        else:
            related_credit_notes = self.related_credit_notes

        related_invoice: None | str | Unset
        if isinstance(self.related_invoice, Unset):
            related_invoice = UNSET
        else:
            related_invoice = self.related_invoice

        related_payments: None | str | Unset
        if isinstance(self.related_payments, Unset):
            related_payments = UNSET
        else:
            related_payments = self.related_payments

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if additional_text is not UNSET:
            field_dict["additional_text"] = additional_text
        if balance_adjustment is not UNSET:
            field_dict["balance_adjustment"] = balance_adjustment
        if amount is not UNSET:
            field_dict["amount"] = amount
        if amount_ref is not UNSET:
            field_dict["amount_ref"] = amount_ref
        if amount_with_rounding is not UNSET:
            field_dict["amount_with_rounding"] = amount_with_rounding
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if approvals_count is not UNSET:
            field_dict["approvals_count"] = approvals_count
        if approvers is not UNSET:
            field_dict["approvers"] = approvers
        if approver_settings is not UNSET:
            field_dict["approver_settings"] = approver_settings
        if balance is not UNSET:
            field_dict["balance"] = balance
        if balance_ref is not UNSET:
            field_dict["balance_ref"] = balance_ref
        if bank is not UNSET:
            field_dict["bank"] = bank
        if bank_display is not UNSET:
            field_dict["bank_display"] = bank_display
        if base_currency is not UNSET:
            field_dict["base_currency"] = base_currency
        if base_currency_name is not UNSET:
            field_dict["base_currency_name"] = base_currency_name
        if base_currency_symbol is not UNSET:
            field_dict["base_currency_symbol"] = base_currency_symbol
        if billing_option is not UNSET:
            field_dict["billing_option"] = billing_option
        if billing_option_display is not UNSET:
            field_dict["billing_option_display"] = billing_option_display
        if can_send_email is not UNSET:
            field_dict["can_send_email"] = can_send_email
        if city is not UNSET:
            field_dict["city"] = city
        if client is not UNSET:
            field_dict["client"] = client
        if client_address is not UNSET:
            field_dict["client_address"] = client_address
        if client_currency is not UNSET:
            field_dict["client_currency"] = client_currency
        if client_currency_name is not UNSET:
            field_dict["client_currency_name"] = client_currency_name
        if client_currency_symbol is not UNSET:
            field_dict["client_currency_symbol"] = client_currency_symbol
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if code is not UNSET:
            field_dict["code"] = code
        if credit_note is not UNSET:
            field_dict["credit_note"] = credit_note
        if credit_note_absolute_url is not UNSET:
            field_dict["credit_note_absolute_url"] = credit_note_absolute_url
        if credit_note_url is not UNSET:
            field_dict["credit_note_url"] = credit_note_url
        if currency_rate is not UNSET:
            field_dict["currency_rate"] = currency_rate
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if date_validated is not UNSET:
            field_dict["date_validated"] = date_validated
        if delivery_address is not UNSET:
            field_dict["delivery_address"] = delivery_address
        if detail_url is not UNSET:
            field_dict["detail_url"] = detail_url
        if due_date is not UNSET:
            field_dict["due_date"] = due_date
        if email_logs is not UNSET:
            field_dict["email_logs"] = email_logs
        if followup_due is not UNSET:
            field_dict["followup_due"] = followup_due
        if font_size is not UNSET:
            field_dict["font_size"] = font_size
        if group is not UNSET:
            field_dict["group"] = group
        if has_payments is not UNSET:
            field_dict["has_payments"] = has_payments
        if import_date is not UNSET:
            field_dict["import_date"] = import_date
        if insource_team is not UNSET:
            field_dict["insource_team"] = insource_team
        if insource_team_display is not UNSET:
            field_dict["insource_team_display"] = insource_team_display
        if invoice_date is not UNSET:
            field_dict["invoice_date"] = invoice_date
        if invoice_email_cc is not UNSET:
            field_dict["invoice_email_cc"] = invoice_email_cc
        if invoice_email_bcc is not UNSET:
            field_dict["invoice_email_bcc"] = invoice_email_bcc
        if invoice_email_subject is not UNSET:
            field_dict["invoice_email_subject"] = invoice_email_subject
        if invoice_email_to is not UNSET:
            field_dict["invoice_email_to"] = invoice_email_to
        if invoice_followups is not UNSET:
            field_dict["invoice_followups"] = invoice_followups
        if is_approved is not UNSET:
            field_dict["is_approved"] = is_approved
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if is_closed is not UNSET:
            field_dict["is_closed"] = is_closed
        if is_imported is not UNSET:
            field_dict["is_imported"] = is_imported
        if is_paid is not UNSET:
            field_dict["is_paid"] = is_paid
        if is_scheduled is not UNSET:
            field_dict["is_scheduled"] = is_scheduled
        if is_sent is not UNSET:
            field_dict["is_sent"] = is_sent
        if is_valid is not UNSET:
            field_dict["is_valid"] = is_valid
        if items_url is not UNSET:
            field_dict["items_url"] = items_url
        if language is not UNSET:
            field_dict["language"] = language
        if mission is not UNSET:
            field_dict["mission"] = mission
        if not_sent_notes is not UNSET:
            field_dict["not_sent_notes"] = not_sent_notes
        if number is not UNSET:
            field_dict["number"] = number
        if org is not UNSET:
            field_dict["org"] = org
        if past_due_days is not UNSET:
            field_dict["past_due_days"] = past_due_days
        if payable_rounding_amount is not UNSET:
            field_dict["payable_rounding_amount"] = payable_rounding_amount
        if payment_date is not UNSET:
            field_dict["payment_date"] = payment_date
        if pdf_is_up_to_date is not UNSET:
            field_dict["pdf_is_up_to_date"] = pdf_is_up_to_date
        if period_end_date is not UNSET:
            field_dict["period_end_date"] = period_end_date
        if period_start_date is not UNSET:
            field_dict["period_start_date"] = period_start_date
        if pk is not UNSET:
            field_dict["pk"] = pk
        if project is not UNSET:
            field_dict["project"] = project
        if project_business_title is not UNSET:
            field_dict["project_business_title"] = project_business_title
        if project_display is not UNSET:
            field_dict["project_display"] = project_display
        if project_sage_id is not UNSET:
            field_dict["project_sage_id"] = project_sage_id
        if project_tax_rate is not UNSET:
            field_dict["project_tax_rate"] = project_tax_rate
        if purchase_order is not UNSET:
            field_dict["purchase_order"] = purchase_order
        if quickbooks_id is not UNSET:
            field_dict["quickbooks_id"] = quickbooks_id
        if references is not UNSET:
            field_dict["references"] = references
        if revision_annex_contract_context is not UNSET:
            field_dict["revision_annex_contract_context"] = revision_annex_contract_context
        if revision_settings_context is not UNSET:
            field_dict["revision_settings_context"] = revision_settings_context
        if sage_id is not UNSET:
            field_dict["sage_id"] = sage_id
        if send_on_date is not UNSET:
            field_dict["send_on_date"] = send_on_date
        if send_on_time is not UNSET:
            field_dict["send_on_time"] = send_on_time
        if show_contractor_invoicing_table is not UNSET:
            field_dict["show_contractor_invoicing_table"] = show_contractor_invoicing_table
        if show_invoice_history is not UNSET:
            field_dict["show_invoice_history"] = show_invoice_history
        if show_payments is not UNSET:
            field_dict["show_payments"] = show_payments
        if siren is not UNSET:
            field_dict["siren"] = siren
        if siret is not UNSET:
            field_dict["siret"] = siret
        if status is not UNSET:
            field_dict["status"] = status
        if status_display is not UNSET:
            field_dict["status_display"] = status_display
        if styleguide is not UNSET:
            field_dict["styleguide"] = styleguide
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if subtotal_ref is not UNSET:
            field_dict["subtotal_ref"] = subtotal_ref
        if sync_data is not UNSET:
            field_dict["sync_data"] = sync_data
        if sync_date is not UNSET:
            field_dict["sync_date"] = sync_date
        if tax is not UNSET:
            field_dict["tax"] = tax
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if tax_enabled is not UNSET:
            field_dict["tax_enabled"] = tax_enabled
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if team is not UNSET:
            field_dict["team"] = team
        if team_display is not UNSET:
            field_dict["team_display"] = team_display
        if type_ is not UNSET:
            field_dict["type"] = type_
        if type_display is not UNSET:
            field_dict["type_display"] = type_display
        if comments_count is not UNSET:
            field_dict["comments_count"] = comments_count
        if zip_code is not UNSET:
            field_dict["zip_code"] = zip_code
        if related_credit_notes is not UNSET:
            field_dict["related_credit_notes"] = related_credit_notes
        if related_invoice is not UNSET:
            field_dict["related_invoice"] = related_invoice
        if related_payments is not UNSET:
            field_dict["related_payments"] = related_payments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invoice_simple_accounts_type_0 import InvoiceSimpleAccountsType0
        from ..models.tax_code_nested import TaxCodeNested

        d = dict(src_dict)

        def _parse_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_url = _parse_absolute_url(d.pop("absolute_url", UNSET))

        def _parse_accounts(data: object) -> InvoiceSimpleAccountsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                accounts_type_0 = InvoiceSimpleAccountsType0.from_dict(data)

                return accounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InvoiceSimpleAccountsType0 | None | Unset, data)

        accounts = _parse_accounts(d.pop("accounts", UNSET))

        def _parse_additional_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        additional_text = _parse_additional_text(d.pop("additional_text", UNSET))

        def _parse_balance_adjustment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        balance_adjustment = _parse_balance_adjustment(d.pop("balance_adjustment", UNSET))

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_amount_ref(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount_ref = _parse_amount_ref(d.pop("amount_ref", UNSET))

        def _parse_amount_with_rounding(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_with_rounding = _parse_amount_with_rounding(d.pop("amount_with_rounding", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_approvals_count(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approvals_count = _parse_approvals_count(d.pop("approvals_count", UNSET))

        def _parse_approvers(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                approvers_type_0 = []
                _approvers_type_0 = data
                for approvers_type_0_item_data in _approvers_type_0:

                    def _parse_approvers_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    approvers_type_0_item = _parse_approvers_type_0_item(approvers_type_0_item_data)

                    approvers_type_0.append(approvers_type_0_item)

                return approvers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        approvers = _parse_approvers(d.pop("approvers", UNSET))

        def _parse_approver_settings(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        approver_settings = _parse_approver_settings(d.pop("approver_settings", UNSET))

        def _parse_balance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        balance = _parse_balance(d.pop("balance", UNSET))

        def _parse_balance_ref(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        balance_ref = _parse_balance_ref(d.pop("balance_ref", UNSET))

        def _parse_bank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bank = _parse_bank(d.pop("bank", UNSET))

        def _parse_bank_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_display = _parse_bank_display(d.pop("bank_display", UNSET))

        def _parse_base_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_currency = _parse_base_currency(d.pop("base_currency", UNSET))

        def _parse_base_currency_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_currency_name = _parse_base_currency_name(d.pop("base_currency_name", UNSET))

        def _parse_base_currency_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_currency_symbol = _parse_base_currency_symbol(d.pop("base_currency_symbol", UNSET))

        def _parse_billing_option(
            data: object,
        ) -> (
            InvoiceSimpleBillingOptionType1
            | InvoiceSimpleBillingOptionType2Type1
            | InvoiceSimpleBillingOptionType3Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                billing_option_type_1 = InvoiceSimpleBillingOptionType1(data)

                return billing_option_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                billing_option_type_2_type_1 = InvoiceSimpleBillingOptionType2Type1(data)

                return billing_option_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                billing_option_type_3_type_1 = InvoiceSimpleBillingOptionType3Type1(data)

                return billing_option_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                InvoiceSimpleBillingOptionType1
                | InvoiceSimpleBillingOptionType2Type1
                | InvoiceSimpleBillingOptionType3Type1
                | None
                | Unset,
                data,
            )

        billing_option = _parse_billing_option(d.pop("billing_option", UNSET))

        def _parse_billing_option_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_option_display = _parse_billing_option_display(
            d.pop("billing_option_display", UNSET)
        )

        def _parse_can_send_email(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_send_email = _parse_can_send_email(d.pop("can_send_email", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))

        def _parse_client(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client = _parse_client(d.pop("client", UNSET))

        def _parse_client_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_address = _parse_client_address(d.pop("client_address", UNSET))

        def _parse_client_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client_currency = _parse_client_currency(d.pop("client_currency", UNSET))

        def _parse_client_currency_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_currency_name = _parse_client_currency_name(d.pop("client_currency_name", UNSET))

        def _parse_client_currency_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_currency_symbol = _parse_client_currency_symbol(
            d.pop("client_currency_symbol", UNSET)
        )

        def _parse_client_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_name = _parse_client_name(d.pop("client_name", UNSET))

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))

        def _parse_credit_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_note = _parse_credit_note(d.pop("credit_note", UNSET))

        def _parse_credit_note_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_note_absolute_url = _parse_credit_note_absolute_url(
            d.pop("credit_note_absolute_url", UNSET)
        )

        def _parse_credit_note_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_note_url = _parse_credit_note_url(d.pop("credit_note_url", UNSET))

        def _parse_currency_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        currency_rate = _parse_currency_rate(d.pop("currency_rate", UNSET))

        def _parse_custom_fields(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("custom_fields", UNSET))

        def _parse_date_validated(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_validated_type_0 = datetime.date.fromisoformat(data)

                return date_validated_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date_validated = _parse_date_validated(d.pop("date_validated", UNSET))

        def _parse_delivery_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_address = _parse_delivery_address(d.pop("delivery_address", UNSET))

        def _parse_detail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail_url = _parse_detail_url(d.pop("detail_url", UNSET))

        def _parse_due_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        due_date = _parse_due_date(d.pop("due_date", UNSET))

        def _parse_email_logs(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_logs = _parse_email_logs(d.pop("email_logs", UNSET))

        def _parse_followup_due(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        followup_due = _parse_followup_due(d.pop("followup_due", UNSET))

        def _parse_font_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        font_size = _parse_font_size(d.pop("font_size", UNSET))

        def _parse_group(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group = _parse_group(d.pop("group", UNSET))

        def _parse_has_payments(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        has_payments = _parse_has_payments(d.pop("has_payments", UNSET))

        def _parse_import_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                import_date_type_0 = datetime.date.fromisoformat(data)

                return import_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        import_date = _parse_import_date(d.pop("import_date", UNSET))

        def _parse_insource_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        insource_team = _parse_insource_team(d.pop("insource_team", UNSET))

        def _parse_insource_team_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        insource_team_display = _parse_insource_team_display(d.pop("insource_team_display", UNSET))

        def _parse_invoice_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_date_type_0 = datetime.date.fromisoformat(data)

                return invoice_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        invoice_date = _parse_invoice_date(d.pop("invoice_date", UNSET))

        def _parse_invoice_email_cc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_cc = _parse_invoice_email_cc(d.pop("invoice_email_cc", UNSET))

        def _parse_invoice_email_bcc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_bcc = _parse_invoice_email_bcc(d.pop("invoice_email_bcc", UNSET))

        def _parse_invoice_email_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_subject = _parse_invoice_email_subject(d.pop("invoice_email_subject", UNSET))

        def _parse_invoice_email_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_to = _parse_invoice_email_to(d.pop("invoice_email_to", UNSET))

        def _parse_invoice_followups(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                invoice_followups_type_0 = []
                _invoice_followups_type_0 = data
                for invoice_followups_type_0_item_data in _invoice_followups_type_0:

                    def _parse_invoice_followups_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    invoice_followups_type_0_item = _parse_invoice_followups_type_0_item(
                        invoice_followups_type_0_item_data
                    )

                    invoice_followups_type_0.append(invoice_followups_type_0_item)

                return invoice_followups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        invoice_followups = _parse_invoice_followups(d.pop("invoice_followups", UNSET))

        def _parse_is_approved(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_approved = _parse_is_approved(d.pop("is_approved", UNSET))

        def _parse_is_archived(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_archived = _parse_is_archived(d.pop("is_archived", UNSET))

        def _parse_is_closed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_closed = _parse_is_closed(d.pop("is_closed", UNSET))

        def _parse_is_imported(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_imported = _parse_is_imported(d.pop("is_imported", UNSET))

        def _parse_is_paid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_paid = _parse_is_paid(d.pop("is_paid", UNSET))

        def _parse_is_scheduled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_scheduled = _parse_is_scheduled(d.pop("is_scheduled", UNSET))

        def _parse_is_sent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_sent = _parse_is_sent(d.pop("is_sent", UNSET))

        def _parse_is_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_valid = _parse_is_valid(d.pop("is_valid", UNSET))

        def _parse_items_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        items_url = _parse_items_url(d.pop("items_url", UNSET))

        def _parse_language(
            data: object,
        ) -> (
            InvoiceSimpleLanguageType1
            | InvoiceSimpleLanguageType2Type1
            | InvoiceSimpleLanguageType3Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_1 = InvoiceSimpleLanguageType1(data)

                return language_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_2_type_1 = InvoiceSimpleLanguageType2Type1(data)

                return language_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_3_type_1 = InvoiceSimpleLanguageType3Type1(data)

                return language_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                InvoiceSimpleLanguageType1
                | InvoiceSimpleLanguageType2Type1
                | InvoiceSimpleLanguageType3Type1
                | None
                | Unset,
                data,
            )

        language = _parse_language(d.pop("language", UNSET))

        def _parse_mission(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mission = _parse_mission(d.pop("mission", UNSET))

        def _parse_not_sent_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        not_sent_notes = _parse_not_sent_notes(d.pop("not_sent_notes", UNSET))

        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_org(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        org = _parse_org(d.pop("org", UNSET))

        def _parse_past_due_days(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        past_due_days = _parse_past_due_days(d.pop("past_due_days", UNSET))

        def _parse_payable_rounding_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payable_rounding_amount = _parse_payable_rounding_amount(
            d.pop("payable_rounding_amount", UNSET)
        )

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

        def _parse_pdf_is_up_to_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pdf_is_up_to_date = _parse_pdf_is_up_to_date(d.pop("pdf_is_up_to_date", UNSET))

        def _parse_period_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_end_date_type_0 = datetime.date.fromisoformat(data)

                return period_end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_end_date = _parse_period_end_date(d.pop("period_end_date", UNSET))

        def _parse_period_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_start_date_type_0 = datetime.date.fromisoformat(data)

                return period_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_start_date = _parse_period_start_date(d.pop("period_start_date", UNSET))

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_project_business_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_business_title = _parse_project_business_title(
            d.pop("project_business_title", UNSET)
        )

        def _parse_project_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_display = _parse_project_display(d.pop("project_display", UNSET))

        def _parse_project_sage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_sage_id = _parse_project_sage_id(d.pop("project_sage_id", UNSET))

        def _parse_project_tax_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_tax_rate = _parse_project_tax_rate(d.pop("project_tax_rate", UNSET))

        def _parse_purchase_order(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchase_order = _parse_purchase_order(d.pop("purchase_order", UNSET))

        def _parse_quickbooks_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quickbooks_id = _parse_quickbooks_id(d.pop("quickbooks_id", UNSET))

        def _parse_references(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        references = _parse_references(d.pop("references", UNSET))

        def _parse_revision_annex_contract_context(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision_annex_contract_context = _parse_revision_annex_contract_context(
            d.pop("revision_annex_contract_context", UNSET)
        )

        def _parse_revision_settings_context(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision_settings_context = _parse_revision_settings_context(
            d.pop("revision_settings_context", UNSET)
        )

        def _parse_sage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sage_id = _parse_sage_id(d.pop("sage_id", UNSET))

        def _parse_send_on_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                send_on_date_type_0 = datetime.date.fromisoformat(data)

                return send_on_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        send_on_date = _parse_send_on_date(d.pop("send_on_date", UNSET))

        def _parse_send_on_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        send_on_time = _parse_send_on_time(d.pop("send_on_time", UNSET))

        def _parse_show_contractor_invoicing_table(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_contractor_invoicing_table = _parse_show_contractor_invoicing_table(
            d.pop("show_contractor_invoicing_table", UNSET)
        )

        def _parse_show_invoice_history(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_invoice_history = _parse_show_invoice_history(d.pop("show_invoice_history", UNSET))

        def _parse_show_payments(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_payments = _parse_show_payments(d.pop("show_payments", UNSET))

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

        _status = d.pop("status", UNSET)
        status: InvoiceSimpleStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = InvoiceSimpleStatus(_status)

        def _parse_status_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_display = _parse_status_display(d.pop("status_display", UNSET))

        def _parse_styleguide(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        styleguide = _parse_styleguide(d.pop("styleguide", UNSET))

        def _parse_subtotal(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        subtotal = _parse_subtotal(d.pop("subtotal", UNSET))

        def _parse_subtotal_ref(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        subtotal_ref = _parse_subtotal_ref(d.pop("subtotal_ref", UNSET))

        sync_data = d.pop("sync_data", UNSET)

        def _parse_sync_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sync_date_type_0 = datetime.datetime.fromisoformat(data)

                return sync_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sync_date = _parse_sync_date(d.pop("sync_date", UNSET))

        def _parse_tax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax = _parse_tax(d.pop("tax", UNSET))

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

        def _parse_tax_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        tax_enabled = _parse_tax_enabled(d.pop("tax_enabled", UNSET))

        def _parse_tax_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("tax_rate", UNSET))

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

        _type_ = d.pop("type", UNSET)
        type_: InvoiceSimpleType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = InvoiceSimpleType(_type_)

        def _parse_type_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display = _parse_type_display(d.pop("type_display", UNSET))

        def _parse_comments_count(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments_count = _parse_comments_count(d.pop("comments_count", UNSET))

        def _parse_zip_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zip_code = _parse_zip_code(d.pop("zip_code", UNSET))

        def _parse_related_credit_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        related_credit_notes = _parse_related_credit_notes(d.pop("related_credit_notes", UNSET))

        def _parse_related_invoice(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        related_invoice = _parse_related_invoice(d.pop("related_invoice", UNSET))

        def _parse_related_payments(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        related_payments = _parse_related_payments(d.pop("related_payments", UNSET))

        invoice_simple = cls(
            absolute_url=absolute_url,
            accounts=accounts,
            additional_text=additional_text,
            balance_adjustment=balance_adjustment,
            amount=amount,
            amount_ref=amount_ref,
            amount_with_rounding=amount_with_rounding,
            api_url=api_url,
            approvals_count=approvals_count,
            approvers=approvers,
            approver_settings=approver_settings,
            balance=balance,
            balance_ref=balance_ref,
            bank=bank,
            bank_display=bank_display,
            base_currency=base_currency,
            base_currency_name=base_currency_name,
            base_currency_symbol=base_currency_symbol,
            billing_option=billing_option,
            billing_option_display=billing_option_display,
            can_send_email=can_send_email,
            city=city,
            client=client,
            client_address=client_address,
            client_currency=client_currency,
            client_currency_name=client_currency_name,
            client_currency_symbol=client_currency_symbol,
            client_name=client_name,
            code=code,
            credit_note=credit_note,
            credit_note_absolute_url=credit_note_absolute_url,
            credit_note_url=credit_note_url,
            currency_rate=currency_rate,
            custom_fields=custom_fields,
            date_validated=date_validated,
            delivery_address=delivery_address,
            detail_url=detail_url,
            due_date=due_date,
            email_logs=email_logs,
            followup_due=followup_due,
            font_size=font_size,
            group=group,
            has_payments=has_payments,
            import_date=import_date,
            insource_team=insource_team,
            insource_team_display=insource_team_display,
            invoice_date=invoice_date,
            invoice_email_cc=invoice_email_cc,
            invoice_email_bcc=invoice_email_bcc,
            invoice_email_subject=invoice_email_subject,
            invoice_email_to=invoice_email_to,
            invoice_followups=invoice_followups,
            is_approved=is_approved,
            is_archived=is_archived,
            is_closed=is_closed,
            is_imported=is_imported,
            is_paid=is_paid,
            is_scheduled=is_scheduled,
            is_sent=is_sent,
            is_valid=is_valid,
            items_url=items_url,
            language=language,
            mission=mission,
            not_sent_notes=not_sent_notes,
            number=number,
            org=org,
            past_due_days=past_due_days,
            payable_rounding_amount=payable_rounding_amount,
            payment_date=payment_date,
            pdf_is_up_to_date=pdf_is_up_to_date,
            period_end_date=period_end_date,
            period_start_date=period_start_date,
            pk=pk,
            project=project,
            project_business_title=project_business_title,
            project_display=project_display,
            project_sage_id=project_sage_id,
            project_tax_rate=project_tax_rate,
            purchase_order=purchase_order,
            quickbooks_id=quickbooks_id,
            references=references,
            revision_annex_contract_context=revision_annex_contract_context,
            revision_settings_context=revision_settings_context,
            sage_id=sage_id,
            send_on_date=send_on_date,
            send_on_time=send_on_time,
            show_contractor_invoicing_table=show_contractor_invoicing_table,
            show_invoice_history=show_invoice_history,
            show_payments=show_payments,
            siren=siren,
            siret=siret,
            status=status,
            status_display=status_display,
            styleguide=styleguide,
            subtotal=subtotal,
            subtotal_ref=subtotal_ref,
            sync_data=sync_data,
            sync_date=sync_date,
            tax=tax,
            tax_codes=tax_codes,
            tax_enabled=tax_enabled,
            tax_rate=tax_rate,
            team=team,
            team_display=team_display,
            type_=type_,
            type_display=type_display,
            comments_count=comments_count,
            zip_code=zip_code,
            related_credit_notes=related_credit_notes,
            related_invoice=related_invoice,
            related_payments=related_payments,
        )

        invoice_simple.additional_properties = d
        return invoice_simple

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
