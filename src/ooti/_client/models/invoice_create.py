from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invoice_create_billing_option_type_1 import InvoiceCreateBillingOptionType1
from ..models.invoice_create_billing_option_type_2_type_1 import (
    InvoiceCreateBillingOptionType2Type1,
)
from ..models.invoice_create_billing_option_type_3_type_1 import (
    InvoiceCreateBillingOptionType3Type1,
)
from ..models.invoice_create_language_type_1 import InvoiceCreateLanguageType1
from ..models.invoice_create_language_type_2_type_1 import InvoiceCreateLanguageType2Type1
from ..models.invoice_create_language_type_3_type_1 import InvoiceCreateLanguageType3Type1
from ..models.invoice_create_status import InvoiceCreateStatus
from ..models.invoice_create_type import InvoiceCreateType
from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoiceCreate")


@_attrs_define
class InvoiceCreate:
    """
    Attributes:
        additional_text (None | str | Unset):
        approvals_count (None | str | Unset):
        approvers (list[int | None] | None | Unset):
        approver_settings (None | str | Unset):
        balance (float | None | Unset):
        balance_adjustment (float | None | Unset):
        balance_ref (float | None | Unset):
        bank (int | None | Unset):
        billing_option (InvoiceCreateBillingOptionType1 | InvoiceCreateBillingOptionType2Type1 |
            InvoiceCreateBillingOptionType3Type1 | None | Unset): * `9` - 7 jours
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
        can_send_email (bool | None | Unset):
        city (None | str | Unset):
        client (int | None | Unset):
        client_address (None | str | Unset):
        client_currency (int | None | Unset):
        client_name (None | str | Unset):
        code (None | str | Unset):
        credit_note_absolute_url (None | str | Unset):
        credit_note_url (None | str | Unset):
        currency_rate (float | None | Unset):
        date_validated (datetime.date | None | Unset):
        delivery_address (None | str | Unset):
        followup_due (None | str | Unset):
        font_size (int | None | Unset):
        footer_text (None | str | Unset):
        group (int | None | Unset):
        header_text (None | str | Unset):
        import_date (datetime.date | None | Unset):
        insource_team (int | None | Unset):
        invoice_date (datetime.date | None | Unset):
        invoice_email_subject (None | str | Unset):
        invoice_email_to (None | str | Unset):
        invoice_followups (list[int | None] | None | Unset):
        is_approved (None | str | Unset):
        is_closed (bool | None | Unset):
        is_imported (bool | None | Unset):
        is_paid (bool | None | Unset):
        is_scheduled (bool | None | Unset):
        is_sent (bool | None | Unset):
        is_valid (bool | None | Unset):
        language (InvoiceCreateLanguageType1 | InvoiceCreateLanguageType2Type1 | InvoiceCreateLanguageType3Type1 | None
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
        past_due_days (None | str | Unset):
        payment_date (datetime.date | None | Unset):
        period_end_date (datetime.date | None | Unset):
        period_start_date (datetime.date | None | Unset):
        project (int | None | Unset):
        purchase_order (None | str | Unset):
        quickbooks_id (None | str | Unset):
        references (None | str | Unset):
        sage_id (None | str | Unset):
        send_on_date (datetime.date | None | Unset):
        send_on_time (None | str | Unset):
        show_contractor_invoicing_table (bool | None | Unset):
        show_invoice_history (bool | None | Unset):
        show_payments (bool | None | Unset):
        siren (None | str | Unset):
        status (InvoiceCreateStatus | Unset): * `not_valid_auto` - Brouillon généré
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
        styleguide (int | None | Unset):
        subtotal (float | None | Unset):
        subtotal_ref (float | None | Unset):
        tax (None | str | Unset):
        tax_enabled (bool | None | Unset):
        tax_rate (float | None | Unset):
        team (int | None | Unset):
        type_ (InvoiceCreateType | Unset): * `12` - Production - Mandat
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
        zip_code (None | str | Unset):
    """

    additional_text: None | str | Unset = UNSET
    approvals_count: None | str | Unset = UNSET
    approvers: list[int | None] | None | Unset = UNSET
    approver_settings: None | str | Unset = UNSET
    balance: float | None | Unset = UNSET
    balance_adjustment: float | None | Unset = UNSET
    balance_ref: float | None | Unset = UNSET
    bank: int | None | Unset = UNSET
    billing_option: (
        InvoiceCreateBillingOptionType1
        | InvoiceCreateBillingOptionType2Type1
        | InvoiceCreateBillingOptionType3Type1
        | None
        | Unset
    ) = UNSET
    can_send_email: bool | None | Unset = UNSET
    city: None | str | Unset = UNSET
    client: int | None | Unset = UNSET
    client_address: None | str | Unset = UNSET
    client_currency: int | None | Unset = UNSET
    client_name: None | str | Unset = UNSET
    code: None | str | Unset = UNSET
    credit_note_absolute_url: None | str | Unset = UNSET
    credit_note_url: None | str | Unset = UNSET
    currency_rate: float | None | Unset = UNSET
    date_validated: datetime.date | None | Unset = UNSET
    delivery_address: None | str | Unset = UNSET
    followup_due: None | str | Unset = UNSET
    font_size: int | None | Unset = UNSET
    footer_text: None | str | Unset = UNSET
    group: int | None | Unset = UNSET
    header_text: None | str | Unset = UNSET
    import_date: datetime.date | None | Unset = UNSET
    insource_team: int | None | Unset = UNSET
    invoice_date: datetime.date | None | Unset = UNSET
    invoice_email_subject: None | str | Unset = UNSET
    invoice_email_to: None | str | Unset = UNSET
    invoice_followups: list[int | None] | None | Unset = UNSET
    is_approved: None | str | Unset = UNSET
    is_closed: bool | None | Unset = UNSET
    is_imported: bool | None | Unset = UNSET
    is_paid: bool | None | Unset = UNSET
    is_scheduled: bool | None | Unset = UNSET
    is_sent: bool | None | Unset = UNSET
    is_valid: bool | None | Unset = UNSET
    language: (
        InvoiceCreateLanguageType1
        | InvoiceCreateLanguageType2Type1
        | InvoiceCreateLanguageType3Type1
        | None
        | Unset
    ) = UNSET
    mission: None | str | Unset = UNSET
    not_sent_notes: None | str | Unset = UNSET
    number: None | str | Unset = UNSET
    past_due_days: None | str | Unset = UNSET
    payment_date: datetime.date | None | Unset = UNSET
    period_end_date: datetime.date | None | Unset = UNSET
    period_start_date: datetime.date | None | Unset = UNSET
    project: int | None | Unset = UNSET
    purchase_order: None | str | Unset = UNSET
    quickbooks_id: None | str | Unset = UNSET
    references: None | str | Unset = UNSET
    sage_id: None | str | Unset = UNSET
    send_on_date: datetime.date | None | Unset = UNSET
    send_on_time: None | str | Unset = UNSET
    show_contractor_invoicing_table: bool | None | Unset = UNSET
    show_invoice_history: bool | None | Unset = UNSET
    show_payments: bool | None | Unset = UNSET
    siren: None | str | Unset = UNSET
    status: InvoiceCreateStatus | Unset = UNSET
    styleguide: int | None | Unset = UNSET
    subtotal: float | None | Unset = UNSET
    subtotal_ref: float | None | Unset = UNSET
    tax: None | str | Unset = UNSET
    tax_enabled: bool | None | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    team: int | None | Unset = UNSET
    type_: InvoiceCreateType | Unset = UNSET
    zip_code: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        additional_text: None | str | Unset
        if isinstance(self.additional_text, Unset):
            additional_text = UNSET
        else:
            additional_text = self.additional_text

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

        balance_adjustment: float | None | Unset
        if isinstance(self.balance_adjustment, Unset):
            balance_adjustment = UNSET
        else:
            balance_adjustment = self.balance_adjustment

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

        billing_option: int | None | Unset
        if isinstance(self.billing_option, Unset):
            billing_option = UNSET
        elif (
            isinstance(self.billing_option, InvoiceCreateBillingOptionType1)
            or isinstance(self.billing_option, InvoiceCreateBillingOptionType2Type1)
            or isinstance(self.billing_option, InvoiceCreateBillingOptionType3Type1)
        ):
            billing_option = self.billing_option.value
        else:
            billing_option = self.billing_option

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

        footer_text: None | str | Unset
        if isinstance(self.footer_text, Unset):
            footer_text = UNSET
        else:
            footer_text = self.footer_text

        group: int | None | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        header_text: None | str | Unset
        if isinstance(self.header_text, Unset):
            header_text = UNSET
        else:
            header_text = self.header_text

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

        invoice_date: None | str | Unset
        if isinstance(self.invoice_date, Unset):
            invoice_date = UNSET
        elif isinstance(self.invoice_date, datetime.date):
            invoice_date = self.invoice_date.isoformat()
        else:
            invoice_date = self.invoice_date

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

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        elif (
            isinstance(self.language, InvoiceCreateLanguageType1)
            or isinstance(self.language, InvoiceCreateLanguageType2Type1)
            or isinstance(self.language, InvoiceCreateLanguageType3Type1)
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

        past_due_days: None | str | Unset
        if isinstance(self.past_due_days, Unset):
            past_due_days = UNSET
        else:
            past_due_days = self.past_due_days

        payment_date: None | str | Unset
        if isinstance(self.payment_date, Unset):
            payment_date = UNSET
        elif isinstance(self.payment_date, datetime.date):
            payment_date = self.payment_date.isoformat()
        else:
            payment_date = self.payment_date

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

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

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

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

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

        tax: None | str | Unset
        if isinstance(self.tax, Unset):
            tax = UNSET
        else:
            tax = self.tax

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

        type_: int | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        zip_code: None | str | Unset
        if isinstance(self.zip_code, Unset):
            zip_code = UNSET
        else:
            zip_code = self.zip_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if additional_text is not UNSET:
            field_dict["additional_text"] = additional_text
        if approvals_count is not UNSET:
            field_dict["approvals_count"] = approvals_count
        if approvers is not UNSET:
            field_dict["approvers"] = approvers
        if approver_settings is not UNSET:
            field_dict["approver_settings"] = approver_settings
        if balance is not UNSET:
            field_dict["balance"] = balance
        if balance_adjustment is not UNSET:
            field_dict["balance_adjustment"] = balance_adjustment
        if balance_ref is not UNSET:
            field_dict["balance_ref"] = balance_ref
        if bank is not UNSET:
            field_dict["bank"] = bank
        if billing_option is not UNSET:
            field_dict["billing_option"] = billing_option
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
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if code is not UNSET:
            field_dict["code"] = code
        if credit_note_absolute_url is not UNSET:
            field_dict["credit_note_absolute_url"] = credit_note_absolute_url
        if credit_note_url is not UNSET:
            field_dict["credit_note_url"] = credit_note_url
        if currency_rate is not UNSET:
            field_dict["currency_rate"] = currency_rate
        if date_validated is not UNSET:
            field_dict["date_validated"] = date_validated
        if delivery_address is not UNSET:
            field_dict["delivery_address"] = delivery_address
        if followup_due is not UNSET:
            field_dict["followup_due"] = followup_due
        if font_size is not UNSET:
            field_dict["font_size"] = font_size
        if footer_text is not UNSET:
            field_dict["footer_text"] = footer_text
        if group is not UNSET:
            field_dict["group"] = group
        if header_text is not UNSET:
            field_dict["header_text"] = header_text
        if import_date is not UNSET:
            field_dict["import_date"] = import_date
        if insource_team is not UNSET:
            field_dict["insource_team"] = insource_team
        if invoice_date is not UNSET:
            field_dict["invoice_date"] = invoice_date
        if invoice_email_subject is not UNSET:
            field_dict["invoice_email_subject"] = invoice_email_subject
        if invoice_email_to is not UNSET:
            field_dict["invoice_email_to"] = invoice_email_to
        if invoice_followups is not UNSET:
            field_dict["invoice_followups"] = invoice_followups
        if is_approved is not UNSET:
            field_dict["is_approved"] = is_approved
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
        if language is not UNSET:
            field_dict["language"] = language
        if mission is not UNSET:
            field_dict["mission"] = mission
        if not_sent_notes is not UNSET:
            field_dict["not_sent_notes"] = not_sent_notes
        if number is not UNSET:
            field_dict["number"] = number
        if past_due_days is not UNSET:
            field_dict["past_due_days"] = past_due_days
        if payment_date is not UNSET:
            field_dict["payment_date"] = payment_date
        if period_end_date is not UNSET:
            field_dict["period_end_date"] = period_end_date
        if period_start_date is not UNSET:
            field_dict["period_start_date"] = period_start_date
        if project is not UNSET:
            field_dict["project"] = project
        if purchase_order is not UNSET:
            field_dict["purchase_order"] = purchase_order
        if quickbooks_id is not UNSET:
            field_dict["quickbooks_id"] = quickbooks_id
        if references is not UNSET:
            field_dict["references"] = references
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
        if status is not UNSET:
            field_dict["status"] = status
        if styleguide is not UNSET:
            field_dict["styleguide"] = styleguide
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if subtotal_ref is not UNSET:
            field_dict["subtotal_ref"] = subtotal_ref
        if tax is not UNSET:
            field_dict["tax"] = tax
        if tax_enabled is not UNSET:
            field_dict["tax_enabled"] = tax_enabled
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if team is not UNSET:
            field_dict["team"] = team
        if type_ is not UNSET:
            field_dict["type"] = type_
        if zip_code is not UNSET:
            field_dict["zip_code"] = zip_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_additional_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        additional_text = _parse_additional_text(d.pop("additional_text", UNSET))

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

        def _parse_balance_adjustment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        balance_adjustment = _parse_balance_adjustment(d.pop("balance_adjustment", UNSET))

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

        def _parse_billing_option(
            data: object,
        ) -> (
            InvoiceCreateBillingOptionType1
            | InvoiceCreateBillingOptionType2Type1
            | InvoiceCreateBillingOptionType3Type1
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
                billing_option_type_1 = InvoiceCreateBillingOptionType1(data)

                return billing_option_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                billing_option_type_2_type_1 = InvoiceCreateBillingOptionType2Type1(data)

                return billing_option_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                billing_option_type_3_type_1 = InvoiceCreateBillingOptionType3Type1(data)

                return billing_option_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                InvoiceCreateBillingOptionType1
                | InvoiceCreateBillingOptionType2Type1
                | InvoiceCreateBillingOptionType3Type1
                | None
                | Unset,
                data,
            )

        billing_option = _parse_billing_option(d.pop("billing_option", UNSET))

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

        def _parse_footer_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        footer_text = _parse_footer_text(d.pop("footer_text", UNSET))

        def _parse_group(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group = _parse_group(d.pop("group", UNSET))

        def _parse_header_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        header_text = _parse_header_text(d.pop("header_text", UNSET))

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

        def _parse_language(
            data: object,
        ) -> (
            InvoiceCreateLanguageType1
            | InvoiceCreateLanguageType2Type1
            | InvoiceCreateLanguageType3Type1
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
                language_type_1 = InvoiceCreateLanguageType1(data)

                return language_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_2_type_1 = InvoiceCreateLanguageType2Type1(data)

                return language_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_3_type_1 = InvoiceCreateLanguageType3Type1(data)

                return language_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                InvoiceCreateLanguageType1
                | InvoiceCreateLanguageType2Type1
                | InvoiceCreateLanguageType3Type1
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

        def _parse_past_due_days(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        past_due_days = _parse_past_due_days(d.pop("past_due_days", UNSET))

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

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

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

        _status = d.pop("status", UNSET)
        status: InvoiceCreateStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = InvoiceCreateStatus(_status)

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

        def _parse_tax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax = _parse_tax(d.pop("tax", UNSET))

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

        _type_ = d.pop("type", UNSET)
        type_: InvoiceCreateType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = InvoiceCreateType(_type_)

        def _parse_zip_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zip_code = _parse_zip_code(d.pop("zip_code", UNSET))

        invoice_create = cls(
            additional_text=additional_text,
            approvals_count=approvals_count,
            approvers=approvers,
            approver_settings=approver_settings,
            balance=balance,
            balance_adjustment=balance_adjustment,
            balance_ref=balance_ref,
            bank=bank,
            billing_option=billing_option,
            can_send_email=can_send_email,
            city=city,
            client=client,
            client_address=client_address,
            client_currency=client_currency,
            client_name=client_name,
            code=code,
            credit_note_absolute_url=credit_note_absolute_url,
            credit_note_url=credit_note_url,
            currency_rate=currency_rate,
            date_validated=date_validated,
            delivery_address=delivery_address,
            followup_due=followup_due,
            font_size=font_size,
            footer_text=footer_text,
            group=group,
            header_text=header_text,
            import_date=import_date,
            insource_team=insource_team,
            invoice_date=invoice_date,
            invoice_email_subject=invoice_email_subject,
            invoice_email_to=invoice_email_to,
            invoice_followups=invoice_followups,
            is_approved=is_approved,
            is_closed=is_closed,
            is_imported=is_imported,
            is_paid=is_paid,
            is_scheduled=is_scheduled,
            is_sent=is_sent,
            is_valid=is_valid,
            language=language,
            mission=mission,
            not_sent_notes=not_sent_notes,
            number=number,
            past_due_days=past_due_days,
            payment_date=payment_date,
            period_end_date=period_end_date,
            period_start_date=period_start_date,
            project=project,
            purchase_order=purchase_order,
            quickbooks_id=quickbooks_id,
            references=references,
            sage_id=sage_id,
            send_on_date=send_on_date,
            send_on_time=send_on_time,
            show_contractor_invoicing_table=show_contractor_invoicing_table,
            show_invoice_history=show_invoice_history,
            show_payments=show_payments,
            siren=siren,
            status=status,
            styleguide=styleguide,
            subtotal=subtotal,
            subtotal_ref=subtotal_ref,
            tax=tax,
            tax_enabled=tax_enabled,
            tax_rate=tax_rate,
            team=team,
            type_=type_,
            zip_code=zip_code,
        )

        invoice_create.additional_properties = d
        return invoice_create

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
