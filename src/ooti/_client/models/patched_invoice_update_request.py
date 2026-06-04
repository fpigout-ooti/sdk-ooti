from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.patched_invoice_update_request_billing_option_type_1 import (
    PatchedInvoiceUpdateRequestBillingOptionType1,
)
from ..models.patched_invoice_update_request_billing_option_type_2_type_1 import (
    PatchedInvoiceUpdateRequestBillingOptionType2Type1,
)
from ..models.patched_invoice_update_request_billing_option_type_3_type_1 import (
    PatchedInvoiceUpdateRequestBillingOptionType3Type1,
)
from ..models.patched_invoice_update_request_invoice_template import (
    PatchedInvoiceUpdateRequestInvoiceTemplate,
)
from ..models.patched_invoice_update_request_language_type_1 import (
    PatchedInvoiceUpdateRequestLanguageType1,
)
from ..models.patched_invoice_update_request_language_type_2_type_1 import (
    PatchedInvoiceUpdateRequestLanguageType2Type1,
)
from ..models.patched_invoice_update_request_language_type_3_type_1 import (
    PatchedInvoiceUpdateRequestLanguageType3Type1,
)
from ..models.patched_invoice_update_request_payment_type_type_1 import (
    PatchedInvoiceUpdateRequestPaymentTypeType1,
)
from ..models.patched_invoice_update_request_payment_type_type_2_type_1 import (
    PatchedInvoiceUpdateRequestPaymentTypeType2Type1,
)
from ..models.patched_invoice_update_request_payment_type_type_3_type_1 import (
    PatchedInvoiceUpdateRequestPaymentTypeType3Type1,
)
from ..models.patched_invoice_update_request_status import PatchedInvoiceUpdateRequestStatus
from ..models.patched_invoice_update_request_type import PatchedInvoiceUpdateRequestType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedInvoiceUpdateRequest")


@_attrs_define
class PatchedInvoiceUpdateRequest:
    """
    Attributes:
        advance_deducted (float | None | Unset):
        amount (float | None | Unset):
        amount_ref (float | None | Unset):
        balance (float | None | Unset):
        balance_adjustment (float | None | Unset):
        balance_ref (float | None | Unset):
        billing_option (None | PatchedInvoiceUpdateRequestBillingOptionType1 |
            PatchedInvoiceUpdateRequestBillingOptionType2Type1 | PatchedInvoiceUpdateRequestBillingOptionType3Type1 |
            Unset): * `9` - 7 jours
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
        city (None | str | Unset):
        client_address (None | str | Unset):
        client_name (None | str | Unset):
        code (None | str | Unset):
        currency_rate_display (float | None | Unset):
        date_validated (datetime.date | None | Unset):
        delivery_address (None | str | Unset):
        description (None | str | Unset):
        group (int | None | Unset):
        invoice_followup_template (int | None | Unset):
        invoice_followups (list[int | None] | None | Unset):
        invoice_template (PatchedInvoiceUpdateRequestInvoiceTemplate | Unset): * `incremental` - Incrémentale
            * `cumulative` - Cumulatif
            * `incremental_detail` - Incrémentiel Détaillé
            * `cumulative_detail` - Cumulatif Détaillé
            * `no_progress` - Sans avancement
            * `only_amount` - Sans avancement ni précédemment facturé
            * `billable_cumulative` - Facturé Cumulatif (beta)
            * `only_billable` - Montant seulement
            * `co_contractors` - Facturable
        is_archived (bool | None | Unset):
        is_closed (bool | None | Unset):
        is_imported (bool | None | Unset):
        is_litigious (bool | None | Unset):
        is_paid (bool | None | Unset):
        is_scheduled (bool | None | Unset):
        is_sent (bool | None | Unset):
        is_valid (bool | None | Unset):
        number (None | str | Unset):
        payable_rounding_amount (None | str | Unset): Ajustement d'arrondi Factur-X (BT-114), limité à ±2 centimes
        payment_date (datetime.date | None | Unset):
        payment_type (None | PatchedInvoiceUpdateRequestPaymentTypeType1 |
            PatchedInvoiceUpdateRequestPaymentTypeType2Type1 | PatchedInvoiceUpdateRequestPaymentTypeType3Type1 | Unset): *
            `E` - Espèces
            * `C` - Chèque
            * `U` - Carte
            * `L` - LCR
            * `V` - Virement
            * `P` - Prélèvement
            * `A` - Compensation
            * `S` - Aucun
        quickbooks_id (None | str | Unset):
        sage_id (None | str | Unset):
        show_client_vat_id (bool | None | Unset):
        show_contractor_invoicing_table (bool | None | Unset):
        show_expense_receipts (bool | None | Unset):
        show_invoice_history (bool | None | Unset):
        show_payments (bool | None | Unset):
        siren (None | str | Unset):
        siret (None | str | Unset):
        subtotal (float | None | Unset):
        subtotal_ref (float | None | Unset):
        sync_date (datetime.datetime | None | Unset):
        use_old_template (bool | None | Unset):
        with_advance (bool | None | Unset):
        additional_text (None | str | Unset):
        bank (int | None | Unset):
        client (int | None | Unset):
        client_currency (int | None | Unset):
        currency_rate (float | None | Unset):
        default_client_fee_pct (float | None | Unset):
        font_size (int | None | Unset):
        footer_text (None | str | Unset):
        header_text (None | str | Unset):
        insource_team (int | None | Unset):
        invoice_date (datetime.date | None | Unset):
        invoice_email_bcc (None | str | Unset):
        invoice_email_body (None | str | Unset):
        invoice_email_cc (None | str | Unset):
        invoice_email_from (None | str | Unset):
        invoice_email_subject (None | str | Unset):
        invoice_email_template (int | None | Unset):
        invoice_email_to (None | str | Unset):
        invoice_line_padding (int | None | Unset):
        invoice_name_from (None | str | Unset):
        language (None | PatchedInvoiceUpdateRequestLanguageType1 | PatchedInvoiceUpdateRequestLanguageType2Type1 |
            PatchedInvoiceUpdateRequestLanguageType3Type1 | Unset): * `fr` - Français
            * `en` - Anglais
            * `it` - Italien
            * `es` - Espagnol
            * `pt` - Portugais
            * `nl` - Hollandais
            * `de` - Allemand
            * `pt-BR` - Portuguese (Brazil)
        margin_left (int | None | Unset): Marge de gauche en mm
        margin_right (int | None | Unset): Marge de droite en mm
        mission (None | str | Unset):
        multi_tax_enabled (bool | None | Unset):
        not_sent_notes (None | str | Unset):
        period_end_date (datetime.date | None | Unset):
        period_start_date (datetime.date | None | Unset):
        project (int | None | Unset):
        purchase_order (None | str | Unset):
        references (None | str | Unset):
        send_on_date (datetime.date | None | Unset):
        send_on_time (None | str | Unset):
        smtp_setting (int | None | Unset):
        status (PatchedInvoiceUpdateRequestStatus | Unset): * `not_valid_auto` - Brouillon généré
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
        tax_codes (list[int | None] | None | Unset):
        tax_enabled (bool | None | Unset):
        tax_rate (float | None | Unset):
        type_ (PatchedInvoiceUpdateRequestType | Unset): * `12` - Production - Mandat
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

    advance_deducted: float | None | Unset = UNSET
    amount: float | None | Unset = UNSET
    amount_ref: float | None | Unset = UNSET
    balance: float | None | Unset = UNSET
    balance_adjustment: float | None | Unset = UNSET
    balance_ref: float | None | Unset = UNSET
    billing_option: (
        None
        | PatchedInvoiceUpdateRequestBillingOptionType1
        | PatchedInvoiceUpdateRequestBillingOptionType2Type1
        | PatchedInvoiceUpdateRequestBillingOptionType3Type1
        | Unset
    ) = UNSET
    city: None | str | Unset = UNSET
    client_address: None | str | Unset = UNSET
    client_name: None | str | Unset = UNSET
    code: None | str | Unset = UNSET
    currency_rate_display: float | None | Unset = UNSET
    date_validated: datetime.date | None | Unset = UNSET
    delivery_address: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    group: int | None | Unset = UNSET
    invoice_followup_template: int | None | Unset = UNSET
    invoice_followups: list[int | None] | None | Unset = UNSET
    invoice_template: PatchedInvoiceUpdateRequestInvoiceTemplate | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    is_closed: bool | None | Unset = UNSET
    is_imported: bool | None | Unset = UNSET
    is_litigious: bool | None | Unset = UNSET
    is_paid: bool | None | Unset = UNSET
    is_scheduled: bool | None | Unset = UNSET
    is_sent: bool | None | Unset = UNSET
    is_valid: bool | None | Unset = UNSET
    number: None | str | Unset = UNSET
    payable_rounding_amount: None | str | Unset = UNSET
    payment_date: datetime.date | None | Unset = UNSET
    payment_type: (
        None
        | PatchedInvoiceUpdateRequestPaymentTypeType1
        | PatchedInvoiceUpdateRequestPaymentTypeType2Type1
        | PatchedInvoiceUpdateRequestPaymentTypeType3Type1
        | Unset
    ) = UNSET
    quickbooks_id: None | str | Unset = UNSET
    sage_id: None | str | Unset = UNSET
    show_client_vat_id: bool | None | Unset = UNSET
    show_contractor_invoicing_table: bool | None | Unset = UNSET
    show_expense_receipts: bool | None | Unset = UNSET
    show_invoice_history: bool | None | Unset = UNSET
    show_payments: bool | None | Unset = UNSET
    siren: None | str | Unset = UNSET
    siret: None | str | Unset = UNSET
    subtotal: float | None | Unset = UNSET
    subtotal_ref: float | None | Unset = UNSET
    sync_date: datetime.datetime | None | Unset = UNSET
    use_old_template: bool | None | Unset = UNSET
    with_advance: bool | None | Unset = UNSET
    additional_text: None | str | Unset = UNSET
    bank: int | None | Unset = UNSET
    client: int | None | Unset = UNSET
    client_currency: int | None | Unset = UNSET
    currency_rate: float | None | Unset = UNSET
    default_client_fee_pct: float | None | Unset = UNSET
    font_size: int | None | Unset = UNSET
    footer_text: None | str | Unset = UNSET
    header_text: None | str | Unset = UNSET
    insource_team: int | None | Unset = UNSET
    invoice_date: datetime.date | None | Unset = UNSET
    invoice_email_bcc: None | str | Unset = UNSET
    invoice_email_body: None | str | Unset = UNSET
    invoice_email_cc: None | str | Unset = UNSET
    invoice_email_from: None | str | Unset = UNSET
    invoice_email_subject: None | str | Unset = UNSET
    invoice_email_template: int | None | Unset = UNSET
    invoice_email_to: None | str | Unset = UNSET
    invoice_line_padding: int | None | Unset = UNSET
    invoice_name_from: None | str | Unset = UNSET
    language: (
        None
        | PatchedInvoiceUpdateRequestLanguageType1
        | PatchedInvoiceUpdateRequestLanguageType2Type1
        | PatchedInvoiceUpdateRequestLanguageType3Type1
        | Unset
    ) = UNSET
    margin_left: int | None | Unset = UNSET
    margin_right: int | None | Unset = UNSET
    mission: None | str | Unset = UNSET
    multi_tax_enabled: bool | None | Unset = UNSET
    not_sent_notes: None | str | Unset = UNSET
    period_end_date: datetime.date | None | Unset = UNSET
    period_start_date: datetime.date | None | Unset = UNSET
    project: int | None | Unset = UNSET
    purchase_order: None | str | Unset = UNSET
    references: None | str | Unset = UNSET
    send_on_date: datetime.date | None | Unset = UNSET
    send_on_time: None | str | Unset = UNSET
    smtp_setting: int | None | Unset = UNSET
    status: PatchedInvoiceUpdateRequestStatus | Unset = UNSET
    styleguide: int | None | Unset = UNSET
    tax_codes: list[int | None] | None | Unset = UNSET
    tax_enabled: bool | None | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    type_: PatchedInvoiceUpdateRequestType | Unset = UNSET
    zip_code: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        advance_deducted: float | None | Unset
        if isinstance(self.advance_deducted, Unset):
            advance_deducted = UNSET
        else:
            advance_deducted = self.advance_deducted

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

        billing_option: int | None | Unset
        if isinstance(self.billing_option, Unset):
            billing_option = UNSET
        elif (
            isinstance(self.billing_option, PatchedInvoiceUpdateRequestBillingOptionType1)
            or isinstance(self.billing_option, PatchedInvoiceUpdateRequestBillingOptionType2Type1)
            or isinstance(self.billing_option, PatchedInvoiceUpdateRequestBillingOptionType3Type1)
        ):
            billing_option = self.billing_option.value
        else:
            billing_option = self.billing_option

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        client_address: None | str | Unset
        if isinstance(self.client_address, Unset):
            client_address = UNSET
        else:
            client_address = self.client_address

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

        currency_rate_display: float | None | Unset
        if isinstance(self.currency_rate_display, Unset):
            currency_rate_display = UNSET
        else:
            currency_rate_display = self.currency_rate_display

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

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        group: int | None | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        invoice_followup_template: int | None | Unset
        if isinstance(self.invoice_followup_template, Unset):
            invoice_followup_template = UNSET
        else:
            invoice_followup_template = self.invoice_followup_template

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

        invoice_template: str | Unset = UNSET
        if not isinstance(self.invoice_template, Unset):
            invoice_template = self.invoice_template.value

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

        is_litigious: bool | None | Unset
        if isinstance(self.is_litigious, Unset):
            is_litigious = UNSET
        else:
            is_litigious = self.is_litigious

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

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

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

        payment_type: None | str | Unset
        if isinstance(self.payment_type, Unset):
            payment_type = UNSET
        elif (
            isinstance(self.payment_type, PatchedInvoiceUpdateRequestPaymentTypeType1)
            or isinstance(self.payment_type, PatchedInvoiceUpdateRequestPaymentTypeType2Type1)
            or isinstance(self.payment_type, PatchedInvoiceUpdateRequestPaymentTypeType3Type1)
        ):
            payment_type = self.payment_type.value
        else:
            payment_type = self.payment_type

        quickbooks_id: None | str | Unset
        if isinstance(self.quickbooks_id, Unset):
            quickbooks_id = UNSET
        else:
            quickbooks_id = self.quickbooks_id

        sage_id: None | str | Unset
        if isinstance(self.sage_id, Unset):
            sage_id = UNSET
        else:
            sage_id = self.sage_id

        show_client_vat_id: bool | None | Unset
        if isinstance(self.show_client_vat_id, Unset):
            show_client_vat_id = UNSET
        else:
            show_client_vat_id = self.show_client_vat_id

        show_contractor_invoicing_table: bool | None | Unset
        if isinstance(self.show_contractor_invoicing_table, Unset):
            show_contractor_invoicing_table = UNSET
        else:
            show_contractor_invoicing_table = self.show_contractor_invoicing_table

        show_expense_receipts: bool | None | Unset
        if isinstance(self.show_expense_receipts, Unset):
            show_expense_receipts = UNSET
        else:
            show_expense_receipts = self.show_expense_receipts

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

        sync_date: None | str | Unset
        if isinstance(self.sync_date, Unset):
            sync_date = UNSET
        elif isinstance(self.sync_date, datetime.datetime):
            sync_date = self.sync_date.isoformat()
        else:
            sync_date = self.sync_date

        use_old_template: bool | None | Unset
        if isinstance(self.use_old_template, Unset):
            use_old_template = UNSET
        else:
            use_old_template = self.use_old_template

        with_advance: bool | None | Unset
        if isinstance(self.with_advance, Unset):
            with_advance = UNSET
        else:
            with_advance = self.with_advance

        additional_text: None | str | Unset
        if isinstance(self.additional_text, Unset):
            additional_text = UNSET
        else:
            additional_text = self.additional_text

        bank: int | None | Unset
        if isinstance(self.bank, Unset):
            bank = UNSET
        else:
            bank = self.bank

        client: int | None | Unset
        if isinstance(self.client, Unset):
            client = UNSET
        else:
            client = self.client

        client_currency: int | None | Unset
        if isinstance(self.client_currency, Unset):
            client_currency = UNSET
        else:
            client_currency = self.client_currency

        currency_rate: float | None | Unset
        if isinstance(self.currency_rate, Unset):
            currency_rate = UNSET
        else:
            currency_rate = self.currency_rate

        default_client_fee_pct: float | None | Unset
        if isinstance(self.default_client_fee_pct, Unset):
            default_client_fee_pct = UNSET
        else:
            default_client_fee_pct = self.default_client_fee_pct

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

        header_text: None | str | Unset
        if isinstance(self.header_text, Unset):
            header_text = UNSET
        else:
            header_text = self.header_text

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

        invoice_email_bcc: None | str | Unset
        if isinstance(self.invoice_email_bcc, Unset):
            invoice_email_bcc = UNSET
        else:
            invoice_email_bcc = self.invoice_email_bcc

        invoice_email_body: None | str | Unset
        if isinstance(self.invoice_email_body, Unset):
            invoice_email_body = UNSET
        else:
            invoice_email_body = self.invoice_email_body

        invoice_email_cc: None | str | Unset
        if isinstance(self.invoice_email_cc, Unset):
            invoice_email_cc = UNSET
        else:
            invoice_email_cc = self.invoice_email_cc

        invoice_email_from: None | str | Unset
        if isinstance(self.invoice_email_from, Unset):
            invoice_email_from = UNSET
        else:
            invoice_email_from = self.invoice_email_from

        invoice_email_subject: None | str | Unset
        if isinstance(self.invoice_email_subject, Unset):
            invoice_email_subject = UNSET
        else:
            invoice_email_subject = self.invoice_email_subject

        invoice_email_template: int | None | Unset
        if isinstance(self.invoice_email_template, Unset):
            invoice_email_template = UNSET
        else:
            invoice_email_template = self.invoice_email_template

        invoice_email_to: None | str | Unset
        if isinstance(self.invoice_email_to, Unset):
            invoice_email_to = UNSET
        else:
            invoice_email_to = self.invoice_email_to

        invoice_line_padding: int | None | Unset
        if isinstance(self.invoice_line_padding, Unset):
            invoice_line_padding = UNSET
        else:
            invoice_line_padding = self.invoice_line_padding

        invoice_name_from: None | str | Unset
        if isinstance(self.invoice_name_from, Unset):
            invoice_name_from = UNSET
        else:
            invoice_name_from = self.invoice_name_from

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        elif (
            isinstance(self.language, PatchedInvoiceUpdateRequestLanguageType1)
            or isinstance(self.language, PatchedInvoiceUpdateRequestLanguageType2Type1)
            or isinstance(self.language, PatchedInvoiceUpdateRequestLanguageType3Type1)
        ):
            language = self.language.value
        else:
            language = self.language

        margin_left: int | None | Unset
        if isinstance(self.margin_left, Unset):
            margin_left = UNSET
        else:
            margin_left = self.margin_left

        margin_right: int | None | Unset
        if isinstance(self.margin_right, Unset):
            margin_right = UNSET
        else:
            margin_right = self.margin_right

        mission: None | str | Unset
        if isinstance(self.mission, Unset):
            mission = UNSET
        else:
            mission = self.mission

        multi_tax_enabled: bool | None | Unset
        if isinstance(self.multi_tax_enabled, Unset):
            multi_tax_enabled = UNSET
        else:
            multi_tax_enabled = self.multi_tax_enabled

        not_sent_notes: None | str | Unset
        if isinstance(self.not_sent_notes, Unset):
            not_sent_notes = UNSET
        else:
            not_sent_notes = self.not_sent_notes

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

        references: None | str | Unset
        if isinstance(self.references, Unset):
            references = UNSET
        else:
            references = self.references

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

        smtp_setting: int | None | Unset
        if isinstance(self.smtp_setting, Unset):
            smtp_setting = UNSET
        else:
            smtp_setting = self.smtp_setting

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        styleguide: int | None | Unset
        if isinstance(self.styleguide, Unset):
            styleguide = UNSET
        else:
            styleguide = self.styleguide

        tax_codes: list[int | None] | None | Unset
        if isinstance(self.tax_codes, Unset):
            tax_codes = UNSET
        elif isinstance(self.tax_codes, list):
            tax_codes = []
            for tax_codes_type_0_item_data in self.tax_codes:
                tax_codes_type_0_item: int | None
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
        if advance_deducted is not UNSET:
            field_dict["advance_deducted"] = advance_deducted
        if amount is not UNSET:
            field_dict["amount"] = amount
        if amount_ref is not UNSET:
            field_dict["amount_ref"] = amount_ref
        if balance is not UNSET:
            field_dict["balance"] = balance
        if balance_adjustment is not UNSET:
            field_dict["balance_adjustment"] = balance_adjustment
        if balance_ref is not UNSET:
            field_dict["balance_ref"] = balance_ref
        if billing_option is not UNSET:
            field_dict["billing_option"] = billing_option
        if city is not UNSET:
            field_dict["city"] = city
        if client_address is not UNSET:
            field_dict["client_address"] = client_address
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if code is not UNSET:
            field_dict["code"] = code
        if currency_rate_display is not UNSET:
            field_dict["currency_rate_display"] = currency_rate_display
        if date_validated is not UNSET:
            field_dict["date_validated"] = date_validated
        if delivery_address is not UNSET:
            field_dict["delivery_address"] = delivery_address
        if description is not UNSET:
            field_dict["description"] = description
        if group is not UNSET:
            field_dict["group"] = group
        if invoice_followup_template is not UNSET:
            field_dict["invoice_followup_template"] = invoice_followup_template
        if invoice_followups is not UNSET:
            field_dict["invoice_followups"] = invoice_followups
        if invoice_template is not UNSET:
            field_dict["invoice_template"] = invoice_template
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if is_closed is not UNSET:
            field_dict["is_closed"] = is_closed
        if is_imported is not UNSET:
            field_dict["is_imported"] = is_imported
        if is_litigious is not UNSET:
            field_dict["is_litigious"] = is_litigious
        if is_paid is not UNSET:
            field_dict["is_paid"] = is_paid
        if is_scheduled is not UNSET:
            field_dict["is_scheduled"] = is_scheduled
        if is_sent is not UNSET:
            field_dict["is_sent"] = is_sent
        if is_valid is not UNSET:
            field_dict["is_valid"] = is_valid
        if number is not UNSET:
            field_dict["number"] = number
        if payable_rounding_amount is not UNSET:
            field_dict["payable_rounding_amount"] = payable_rounding_amount
        if payment_date is not UNSET:
            field_dict["payment_date"] = payment_date
        if payment_type is not UNSET:
            field_dict["payment_type"] = payment_type
        if quickbooks_id is not UNSET:
            field_dict["quickbooks_id"] = quickbooks_id
        if sage_id is not UNSET:
            field_dict["sage_id"] = sage_id
        if show_client_vat_id is not UNSET:
            field_dict["show_client_vat_id"] = show_client_vat_id
        if show_contractor_invoicing_table is not UNSET:
            field_dict["show_contractor_invoicing_table"] = show_contractor_invoicing_table
        if show_expense_receipts is not UNSET:
            field_dict["show_expense_receipts"] = show_expense_receipts
        if show_invoice_history is not UNSET:
            field_dict["show_invoice_history"] = show_invoice_history
        if show_payments is not UNSET:
            field_dict["show_payments"] = show_payments
        if siren is not UNSET:
            field_dict["siren"] = siren
        if siret is not UNSET:
            field_dict["siret"] = siret
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if subtotal_ref is not UNSET:
            field_dict["subtotal_ref"] = subtotal_ref
        if sync_date is not UNSET:
            field_dict["sync_date"] = sync_date
        if use_old_template is not UNSET:
            field_dict["use_old_template"] = use_old_template
        if with_advance is not UNSET:
            field_dict["with_advance"] = with_advance
        if additional_text is not UNSET:
            field_dict["additional_text"] = additional_text
        if bank is not UNSET:
            field_dict["bank"] = bank
        if client is not UNSET:
            field_dict["client"] = client
        if client_currency is not UNSET:
            field_dict["client_currency"] = client_currency
        if currency_rate is not UNSET:
            field_dict["currency_rate"] = currency_rate
        if default_client_fee_pct is not UNSET:
            field_dict["default_client_fee_pct"] = default_client_fee_pct
        if font_size is not UNSET:
            field_dict["font_size"] = font_size
        if footer_text is not UNSET:
            field_dict["footer_text"] = footer_text
        if header_text is not UNSET:
            field_dict["header_text"] = header_text
        if insource_team is not UNSET:
            field_dict["insource_team"] = insource_team
        if invoice_date is not UNSET:
            field_dict["invoice_date"] = invoice_date
        if invoice_email_bcc is not UNSET:
            field_dict["invoice_email_bcc"] = invoice_email_bcc
        if invoice_email_body is not UNSET:
            field_dict["invoice_email_body"] = invoice_email_body
        if invoice_email_cc is not UNSET:
            field_dict["invoice_email_cc"] = invoice_email_cc
        if invoice_email_from is not UNSET:
            field_dict["invoice_email_from"] = invoice_email_from
        if invoice_email_subject is not UNSET:
            field_dict["invoice_email_subject"] = invoice_email_subject
        if invoice_email_template is not UNSET:
            field_dict["invoice_email_template"] = invoice_email_template
        if invoice_email_to is not UNSET:
            field_dict["invoice_email_to"] = invoice_email_to
        if invoice_line_padding is not UNSET:
            field_dict["invoice_line_padding"] = invoice_line_padding
        if invoice_name_from is not UNSET:
            field_dict["invoice_name_from"] = invoice_name_from
        if language is not UNSET:
            field_dict["language"] = language
        if margin_left is not UNSET:
            field_dict["margin_left"] = margin_left
        if margin_right is not UNSET:
            field_dict["margin_right"] = margin_right
        if mission is not UNSET:
            field_dict["mission"] = mission
        if multi_tax_enabled is not UNSET:
            field_dict["multi_tax_enabled"] = multi_tax_enabled
        if not_sent_notes is not UNSET:
            field_dict["not_sent_notes"] = not_sent_notes
        if period_end_date is not UNSET:
            field_dict["period_end_date"] = period_end_date
        if period_start_date is not UNSET:
            field_dict["period_start_date"] = period_start_date
        if project is not UNSET:
            field_dict["project"] = project
        if purchase_order is not UNSET:
            field_dict["purchase_order"] = purchase_order
        if references is not UNSET:
            field_dict["references"] = references
        if send_on_date is not UNSET:
            field_dict["send_on_date"] = send_on_date
        if send_on_time is not UNSET:
            field_dict["send_on_time"] = send_on_time
        if smtp_setting is not UNSET:
            field_dict["smtp_setting"] = smtp_setting
        if status is not UNSET:
            field_dict["status"] = status
        if styleguide is not UNSET:
            field_dict["styleguide"] = styleguide
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if tax_enabled is not UNSET:
            field_dict["tax_enabled"] = tax_enabled
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if type_ is not UNSET:
            field_dict["type"] = type_
        if zip_code is not UNSET:
            field_dict["zip_code"] = zip_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_advance_deducted(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        advance_deducted = _parse_advance_deducted(d.pop("advance_deducted", UNSET))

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

        def _parse_billing_option(
            data: object,
        ) -> (
            None
            | PatchedInvoiceUpdateRequestBillingOptionType1
            | PatchedInvoiceUpdateRequestBillingOptionType2Type1
            | PatchedInvoiceUpdateRequestBillingOptionType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                billing_option_type_1 = PatchedInvoiceUpdateRequestBillingOptionType1(data)

                return billing_option_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                billing_option_type_2_type_1 = PatchedInvoiceUpdateRequestBillingOptionType2Type1(
                    data
                )

                return billing_option_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                billing_option_type_3_type_1 = PatchedInvoiceUpdateRequestBillingOptionType3Type1(
                    data
                )

                return billing_option_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PatchedInvoiceUpdateRequestBillingOptionType1
                | PatchedInvoiceUpdateRequestBillingOptionType2Type1
                | PatchedInvoiceUpdateRequestBillingOptionType3Type1
                | Unset,
                data,
            )

        billing_option = _parse_billing_option(d.pop("billing_option", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))

        def _parse_client_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_address = _parse_client_address(d.pop("client_address", UNSET))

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

        def _parse_currency_rate_display(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        currency_rate_display = _parse_currency_rate_display(d.pop("currency_rate_display", UNSET))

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

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_group(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group = _parse_group(d.pop("group", UNSET))

        def _parse_invoice_followup_template(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice_followup_template = _parse_invoice_followup_template(
            d.pop("invoice_followup_template", UNSET)
        )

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

        _invoice_template = d.pop("invoice_template", UNSET)
        invoice_template: PatchedInvoiceUpdateRequestInvoiceTemplate | Unset
        if isinstance(_invoice_template, Unset):
            invoice_template = UNSET
        else:
            invoice_template = PatchedInvoiceUpdateRequestInvoiceTemplate(_invoice_template)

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

        def _parse_is_litigious(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_litigious = _parse_is_litigious(d.pop("is_litigious", UNSET))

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

        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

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

        def _parse_payment_type(
            data: object,
        ) -> (
            None
            | PatchedInvoiceUpdateRequestPaymentTypeType1
            | PatchedInvoiceUpdateRequestPaymentTypeType2Type1
            | PatchedInvoiceUpdateRequestPaymentTypeType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_type_type_1 = PatchedInvoiceUpdateRequestPaymentTypeType1(data)

                return payment_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_type_type_2_type_1 = PatchedInvoiceUpdateRequestPaymentTypeType2Type1(data)

                return payment_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_type_type_3_type_1 = PatchedInvoiceUpdateRequestPaymentTypeType3Type1(data)

                return payment_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PatchedInvoiceUpdateRequestPaymentTypeType1
                | PatchedInvoiceUpdateRequestPaymentTypeType2Type1
                | PatchedInvoiceUpdateRequestPaymentTypeType3Type1
                | Unset,
                data,
            )

        payment_type = _parse_payment_type(d.pop("payment_type", UNSET))

        def _parse_quickbooks_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quickbooks_id = _parse_quickbooks_id(d.pop("quickbooks_id", UNSET))

        def _parse_sage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sage_id = _parse_sage_id(d.pop("sage_id", UNSET))

        def _parse_show_client_vat_id(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_client_vat_id = _parse_show_client_vat_id(d.pop("show_client_vat_id", UNSET))

        def _parse_show_contractor_invoicing_table(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_contractor_invoicing_table = _parse_show_contractor_invoicing_table(
            d.pop("show_contractor_invoicing_table", UNSET)
        )

        def _parse_show_expense_receipts(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_expense_receipts = _parse_show_expense_receipts(d.pop("show_expense_receipts", UNSET))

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

        def _parse_use_old_template(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_old_template = _parse_use_old_template(d.pop("use_old_template", UNSET))

        def _parse_with_advance(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        with_advance = _parse_with_advance(d.pop("with_advance", UNSET))

        def _parse_additional_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        additional_text = _parse_additional_text(d.pop("additional_text", UNSET))

        def _parse_bank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bank = _parse_bank(d.pop("bank", UNSET))

        def _parse_client(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client = _parse_client(d.pop("client", UNSET))

        def _parse_client_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client_currency = _parse_client_currency(d.pop("client_currency", UNSET))

        def _parse_currency_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        currency_rate = _parse_currency_rate(d.pop("currency_rate", UNSET))

        def _parse_default_client_fee_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        default_client_fee_pct = _parse_default_client_fee_pct(
            d.pop("default_client_fee_pct", UNSET)
        )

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

        def _parse_header_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        header_text = _parse_header_text(d.pop("header_text", UNSET))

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

        def _parse_invoice_email_bcc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_bcc = _parse_invoice_email_bcc(d.pop("invoice_email_bcc", UNSET))

        def _parse_invoice_email_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_body = _parse_invoice_email_body(d.pop("invoice_email_body", UNSET))

        def _parse_invoice_email_cc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_cc = _parse_invoice_email_cc(d.pop("invoice_email_cc", UNSET))

        def _parse_invoice_email_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_from = _parse_invoice_email_from(d.pop("invoice_email_from", UNSET))

        def _parse_invoice_email_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_subject = _parse_invoice_email_subject(d.pop("invoice_email_subject", UNSET))

        def _parse_invoice_email_template(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice_email_template = _parse_invoice_email_template(
            d.pop("invoice_email_template", UNSET)
        )

        def _parse_invoice_email_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_to = _parse_invoice_email_to(d.pop("invoice_email_to", UNSET))

        def _parse_invoice_line_padding(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice_line_padding = _parse_invoice_line_padding(d.pop("invoice_line_padding", UNSET))

        def _parse_invoice_name_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_name_from = _parse_invoice_name_from(d.pop("invoice_name_from", UNSET))

        def _parse_language(
            data: object,
        ) -> (
            None
            | PatchedInvoiceUpdateRequestLanguageType1
            | PatchedInvoiceUpdateRequestLanguageType2Type1
            | PatchedInvoiceUpdateRequestLanguageType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_1 = PatchedInvoiceUpdateRequestLanguageType1(data)

                return language_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_2_type_1 = PatchedInvoiceUpdateRequestLanguageType2Type1(data)

                return language_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_3_type_1 = PatchedInvoiceUpdateRequestLanguageType3Type1(data)

                return language_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PatchedInvoiceUpdateRequestLanguageType1
                | PatchedInvoiceUpdateRequestLanguageType2Type1
                | PatchedInvoiceUpdateRequestLanguageType3Type1
                | Unset,
                data,
            )

        language = _parse_language(d.pop("language", UNSET))

        def _parse_margin_left(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        margin_left = _parse_margin_left(d.pop("margin_left", UNSET))

        def _parse_margin_right(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        margin_right = _parse_margin_right(d.pop("margin_right", UNSET))

        def _parse_mission(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mission = _parse_mission(d.pop("mission", UNSET))

        def _parse_multi_tax_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multi_tax_enabled = _parse_multi_tax_enabled(d.pop("multi_tax_enabled", UNSET))

        def _parse_not_sent_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        not_sent_notes = _parse_not_sent_notes(d.pop("not_sent_notes", UNSET))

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

        def _parse_references(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        references = _parse_references(d.pop("references", UNSET))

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

        def _parse_smtp_setting(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        smtp_setting = _parse_smtp_setting(d.pop("smtp_setting", UNSET))

        _status = d.pop("status", UNSET)
        status: PatchedInvoiceUpdateRequestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PatchedInvoiceUpdateRequestStatus(_status)

        def _parse_styleguide(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        styleguide = _parse_styleguide(d.pop("styleguide", UNSET))

        def _parse_tax_codes(data: object) -> list[int | None] | None | Unset:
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

                    def _parse_tax_codes_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    tax_codes_type_0_item = _parse_tax_codes_type_0_item(tax_codes_type_0_item_data)

                    tax_codes_type_0.append(tax_codes_type_0_item)

                return tax_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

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

        _type_ = d.pop("type", UNSET)
        type_: PatchedInvoiceUpdateRequestType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PatchedInvoiceUpdateRequestType(_type_)

        def _parse_zip_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zip_code = _parse_zip_code(d.pop("zip_code", UNSET))

        patched_invoice_update_request = cls(
            advance_deducted=advance_deducted,
            amount=amount,
            amount_ref=amount_ref,
            balance=balance,
            balance_adjustment=balance_adjustment,
            balance_ref=balance_ref,
            billing_option=billing_option,
            city=city,
            client_address=client_address,
            client_name=client_name,
            code=code,
            currency_rate_display=currency_rate_display,
            date_validated=date_validated,
            delivery_address=delivery_address,
            description=description,
            group=group,
            invoice_followup_template=invoice_followup_template,
            invoice_followups=invoice_followups,
            invoice_template=invoice_template,
            is_archived=is_archived,
            is_closed=is_closed,
            is_imported=is_imported,
            is_litigious=is_litigious,
            is_paid=is_paid,
            is_scheduled=is_scheduled,
            is_sent=is_sent,
            is_valid=is_valid,
            number=number,
            payable_rounding_amount=payable_rounding_amount,
            payment_date=payment_date,
            payment_type=payment_type,
            quickbooks_id=quickbooks_id,
            sage_id=sage_id,
            show_client_vat_id=show_client_vat_id,
            show_contractor_invoicing_table=show_contractor_invoicing_table,
            show_expense_receipts=show_expense_receipts,
            show_invoice_history=show_invoice_history,
            show_payments=show_payments,
            siren=siren,
            siret=siret,
            subtotal=subtotal,
            subtotal_ref=subtotal_ref,
            sync_date=sync_date,
            use_old_template=use_old_template,
            with_advance=with_advance,
            additional_text=additional_text,
            bank=bank,
            client=client,
            client_currency=client_currency,
            currency_rate=currency_rate,
            default_client_fee_pct=default_client_fee_pct,
            font_size=font_size,
            footer_text=footer_text,
            header_text=header_text,
            insource_team=insource_team,
            invoice_date=invoice_date,
            invoice_email_bcc=invoice_email_bcc,
            invoice_email_body=invoice_email_body,
            invoice_email_cc=invoice_email_cc,
            invoice_email_from=invoice_email_from,
            invoice_email_subject=invoice_email_subject,
            invoice_email_template=invoice_email_template,
            invoice_email_to=invoice_email_to,
            invoice_line_padding=invoice_line_padding,
            invoice_name_from=invoice_name_from,
            language=language,
            margin_left=margin_left,
            margin_right=margin_right,
            mission=mission,
            multi_tax_enabled=multi_tax_enabled,
            not_sent_notes=not_sent_notes,
            period_end_date=period_end_date,
            period_start_date=period_start_date,
            project=project,
            purchase_order=purchase_order,
            references=references,
            send_on_date=send_on_date,
            send_on_time=send_on_time,
            smtp_setting=smtp_setting,
            status=status,
            styleguide=styleguide,
            tax_codes=tax_codes,
            tax_enabled=tax_enabled,
            tax_rate=tax_rate,
            type_=type_,
            zip_code=zip_code,
        )

        patched_invoice_update_request.additional_properties = d
        return patched_invoice_update_request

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
