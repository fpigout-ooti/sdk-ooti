from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.base_quote_language_type_1 import BaseQuoteLanguageType1
from ..models.base_quote_language_type_2_type_1 import BaseQuoteLanguageType2Type1
from ..models.base_quote_language_type_3_type_1 import BaseQuoteLanguageType3Type1
from ..models.base_quote_status import BaseQuoteStatus
from ..models.base_quote_type import BaseQuoteType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tax_code_nested import TaxCodeNested


T = TypeVar("T", bound="BaseQuote")


@_attrs_define
class BaseQuote:
    """
    Attributes:
        absolute_url (None | str | Unset):
        additional_text (None | str | Unset):
        bank (int | None | Unset):
        bank_display (None | str | Unset):
        base_currency (None | str | Unset):
        base_currency_name (None | str | Unset):
        base_currency_symbol (None | str | Unset):
        can_send_email (bool | None | Unset):
        client (int | None | Unset):
        client_currency (int | None | Unset):
        currency_rate (float | None | Unset):
        default_client_fee_pct (float | None | Unset):
        detail_url (None | str | Unset):
        font_size (int | None | Unset):
        footer_text (None | str | Unset):
        header_text (None | str | Unset):
        insource_team (int | None | Unset):
        insource_team_display (None | str | Unset):
        invoice_date (datetime.date | None | Unset):
        invoice_email_bcc (None | str | Unset):
        invoice_email_body (None | str | Unset):
        invoice_email_cc (None | str | Unset):
        invoice_email_from (None | str | Unset):
        invoice_email_subject (None | str | Unset):
        invoice_email_template (int | None | Unset):
        invoice_email_to (None | str | Unset):
        invoice_from_email_display (None | str | Unset):
        invoice_from_name_display (None | str | Unset):
        invoice_line_padding (int | None | Unset):
        invoice_name_from (None | str | Unset):
        invoice_reply_to_email_display (None | str | Unset):
        language (BaseQuoteLanguageType1 | BaseQuoteLanguageType2Type1 | BaseQuoteLanguageType3Type1 | None | Unset): *
            `fr` - Français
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
        pdfs (None | str | Unset):
        pdfs_urls (None | str | Unset):
        period_end_date (datetime.date | None | Unset):
        period_start_date (datetime.date | None | Unset):
        pk (int | None | Unset):
        project (int | None | Unset):
        project_business_title (None | str | Unset):
        project_display (None | str | Unset):
        project_invoicing_url (None | str | Unset):
        project_sage_id (None | str | Unset):
        project_tax_rate (None | str | Unset):
        purchase_order (None | str | Unset):
        references (None | str | Unset):
        send_on_date (datetime.date | None | Unset):
        send_on_time (None | str | Unset):
        show_client_vat_id (bool | None | Unset):
        smtp_setting (int | None | Unset):
        smtp_setting_display (None | str | Unset):
        status (BaseQuoteStatus | Unset): * `draft` - Brouillon
            * `valid` - Validé
            * `sent` - Envoyé
            * `approved` - Approuvée
            * `rejected` - Rejeté
        status_display (None | str | Unset):
        styleguide (int | None | Unset):
        tax_codes (list[None | TaxCodeNested] | None | Unset):
        tax_enabled (bool | None | Unset):
        tax_rate (float | None | Unset):
        team (int | None | Unset):
        team_display (None | str | Unset):
        type_ (BaseQuoteType | Unset): * `1` - Production
            * `2` - Heures
            * `3` - Autre
        type_display (None | str | Unset):
        zip_code (None | str | Unset):
        is_archived (bool | None | Unset):
        client_name (None | str | Unset):
        client_email (None | str | Unset):
        client_currency_name (None | str | Unset):
    """

    absolute_url: None | str | Unset = UNSET
    additional_text: None | str | Unset = UNSET
    bank: int | None | Unset = UNSET
    bank_display: None | str | Unset = UNSET
    base_currency: None | str | Unset = UNSET
    base_currency_name: None | str | Unset = UNSET
    base_currency_symbol: None | str | Unset = UNSET
    can_send_email: bool | None | Unset = UNSET
    client: int | None | Unset = UNSET
    client_currency: int | None | Unset = UNSET
    currency_rate: float | None | Unset = UNSET
    default_client_fee_pct: float | None | Unset = UNSET
    detail_url: None | str | Unset = UNSET
    font_size: int | None | Unset = UNSET
    footer_text: None | str | Unset = UNSET
    header_text: None | str | Unset = UNSET
    insource_team: int | None | Unset = UNSET
    insource_team_display: None | str | Unset = UNSET
    invoice_date: datetime.date | None | Unset = UNSET
    invoice_email_bcc: None | str | Unset = UNSET
    invoice_email_body: None | str | Unset = UNSET
    invoice_email_cc: None | str | Unset = UNSET
    invoice_email_from: None | str | Unset = UNSET
    invoice_email_subject: None | str | Unset = UNSET
    invoice_email_template: int | None | Unset = UNSET
    invoice_email_to: None | str | Unset = UNSET
    invoice_from_email_display: None | str | Unset = UNSET
    invoice_from_name_display: None | str | Unset = UNSET
    invoice_line_padding: int | None | Unset = UNSET
    invoice_name_from: None | str | Unset = UNSET
    invoice_reply_to_email_display: None | str | Unset = UNSET
    language: (
        BaseQuoteLanguageType1
        | BaseQuoteLanguageType2Type1
        | BaseQuoteLanguageType3Type1
        | None
        | Unset
    ) = UNSET
    margin_left: int | None | Unset = UNSET
    margin_right: int | None | Unset = UNSET
    mission: None | str | Unset = UNSET
    multi_tax_enabled: bool | None | Unset = UNSET
    not_sent_notes: None | str | Unset = UNSET
    pdfs: None | str | Unset = UNSET
    pdfs_urls: None | str | Unset = UNSET
    period_end_date: datetime.date | None | Unset = UNSET
    period_start_date: datetime.date | None | Unset = UNSET
    pk: int | None | Unset = UNSET
    project: int | None | Unset = UNSET
    project_business_title: None | str | Unset = UNSET
    project_display: None | str | Unset = UNSET
    project_invoicing_url: None | str | Unset = UNSET
    project_sage_id: None | str | Unset = UNSET
    project_tax_rate: None | str | Unset = UNSET
    purchase_order: None | str | Unset = UNSET
    references: None | str | Unset = UNSET
    send_on_date: datetime.date | None | Unset = UNSET
    send_on_time: None | str | Unset = UNSET
    show_client_vat_id: bool | None | Unset = UNSET
    smtp_setting: int | None | Unset = UNSET
    smtp_setting_display: None | str | Unset = UNSET
    status: BaseQuoteStatus | Unset = UNSET
    status_display: None | str | Unset = UNSET
    styleguide: int | None | Unset = UNSET
    tax_codes: list[None | TaxCodeNested] | None | Unset = UNSET
    tax_enabled: bool | None | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    team: int | None | Unset = UNSET
    team_display: None | str | Unset = UNSET
    type_: BaseQuoteType | Unset = UNSET
    type_display: None | str | Unset = UNSET
    zip_code: None | str | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    client_name: None | str | Unset = UNSET
    client_email: None | str | Unset = UNSET
    client_currency_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.tax_code_nested import TaxCodeNested

        absolute_url: None | str | Unset
        if isinstance(self.absolute_url, Unset):
            absolute_url = UNSET
        else:
            absolute_url = self.absolute_url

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

        can_send_email: bool | None | Unset
        if isinstance(self.can_send_email, Unset):
            can_send_email = UNSET
        else:
            can_send_email = self.can_send_email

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

        detail_url: None | str | Unset
        if isinstance(self.detail_url, Unset):
            detail_url = UNSET
        else:
            detail_url = self.detail_url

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

        invoice_from_email_display: None | str | Unset
        if isinstance(self.invoice_from_email_display, Unset):
            invoice_from_email_display = UNSET
        else:
            invoice_from_email_display = self.invoice_from_email_display

        invoice_from_name_display: None | str | Unset
        if isinstance(self.invoice_from_name_display, Unset):
            invoice_from_name_display = UNSET
        else:
            invoice_from_name_display = self.invoice_from_name_display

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

        invoice_reply_to_email_display: None | str | Unset
        if isinstance(self.invoice_reply_to_email_display, Unset):
            invoice_reply_to_email_display = UNSET
        else:
            invoice_reply_to_email_display = self.invoice_reply_to_email_display

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        elif (
            isinstance(self.language, BaseQuoteLanguageType1)
            or isinstance(self.language, BaseQuoteLanguageType2Type1)
            or isinstance(self.language, BaseQuoteLanguageType3Type1)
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

        project_invoicing_url: None | str | Unset
        if isinstance(self.project_invoicing_url, Unset):
            project_invoicing_url = UNSET
        else:
            project_invoicing_url = self.project_invoicing_url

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

        show_client_vat_id: bool | None | Unset
        if isinstance(self.show_client_vat_id, Unset):
            show_client_vat_id = UNSET
        else:
            show_client_vat_id = self.show_client_vat_id

        smtp_setting: int | None | Unset
        if isinstance(self.smtp_setting, Unset):
            smtp_setting = UNSET
        else:
            smtp_setting = self.smtp_setting

        smtp_setting_display: None | str | Unset
        if isinstance(self.smtp_setting_display, Unset):
            smtp_setting_display = UNSET
        else:
            smtp_setting_display = self.smtp_setting_display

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

        zip_code: None | str | Unset
        if isinstance(self.zip_code, Unset):
            zip_code = UNSET
        else:
            zip_code = self.zip_code

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        client_name: None | str | Unset
        if isinstance(self.client_name, Unset):
            client_name = UNSET
        else:
            client_name = self.client_name

        client_email: None | str | Unset
        if isinstance(self.client_email, Unset):
            client_email = UNSET
        else:
            client_email = self.client_email

        client_currency_name: None | str | Unset
        if isinstance(self.client_currency_name, Unset):
            client_currency_name = UNSET
        else:
            client_currency_name = self.client_currency_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if additional_text is not UNSET:
            field_dict["additional_text"] = additional_text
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
        if can_send_email is not UNSET:
            field_dict["can_send_email"] = can_send_email
        if client is not UNSET:
            field_dict["client"] = client
        if client_currency is not UNSET:
            field_dict["client_currency"] = client_currency
        if currency_rate is not UNSET:
            field_dict["currency_rate"] = currency_rate
        if default_client_fee_pct is not UNSET:
            field_dict["default_client_fee_pct"] = default_client_fee_pct
        if detail_url is not UNSET:
            field_dict["detail_url"] = detail_url
        if font_size is not UNSET:
            field_dict["font_size"] = font_size
        if footer_text is not UNSET:
            field_dict["footer_text"] = footer_text
        if header_text is not UNSET:
            field_dict["header_text"] = header_text
        if insource_team is not UNSET:
            field_dict["insource_team"] = insource_team
        if insource_team_display is not UNSET:
            field_dict["insource_team_display"] = insource_team_display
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
        if invoice_from_email_display is not UNSET:
            field_dict["invoice_from_email_display"] = invoice_from_email_display
        if invoice_from_name_display is not UNSET:
            field_dict["invoice_from_name_display"] = invoice_from_name_display
        if invoice_line_padding is not UNSET:
            field_dict["invoice_line_padding"] = invoice_line_padding
        if invoice_name_from is not UNSET:
            field_dict["invoice_name_from"] = invoice_name_from
        if invoice_reply_to_email_display is not UNSET:
            field_dict["invoice_reply_to_email_display"] = invoice_reply_to_email_display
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
        if pdfs is not UNSET:
            field_dict["pdfs"] = pdfs
        if pdfs_urls is not UNSET:
            field_dict["pdfs_urls"] = pdfs_urls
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
        if project_invoicing_url is not UNSET:
            field_dict["project_invoicing_url"] = project_invoicing_url
        if project_sage_id is not UNSET:
            field_dict["project_sage_id"] = project_sage_id
        if project_tax_rate is not UNSET:
            field_dict["project_tax_rate"] = project_tax_rate
        if purchase_order is not UNSET:
            field_dict["purchase_order"] = purchase_order
        if references is not UNSET:
            field_dict["references"] = references
        if send_on_date is not UNSET:
            field_dict["send_on_date"] = send_on_date
        if send_on_time is not UNSET:
            field_dict["send_on_time"] = send_on_time
        if show_client_vat_id is not UNSET:
            field_dict["show_client_vat_id"] = show_client_vat_id
        if smtp_setting is not UNSET:
            field_dict["smtp_setting"] = smtp_setting
        if smtp_setting_display is not UNSET:
            field_dict["smtp_setting_display"] = smtp_setting_display
        if status is not UNSET:
            field_dict["status"] = status
        if status_display is not UNSET:
            field_dict["status_display"] = status_display
        if styleguide is not UNSET:
            field_dict["styleguide"] = styleguide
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
        if zip_code is not UNSET:
            field_dict["zip_code"] = zip_code
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if client_email is not UNSET:
            field_dict["client_email"] = client_email
        if client_currency_name is not UNSET:
            field_dict["client_currency_name"] = client_currency_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tax_code_nested import TaxCodeNested

        d = dict(src_dict)

        def _parse_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_url = _parse_absolute_url(d.pop("absolute_url", UNSET))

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

        def _parse_can_send_email(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_send_email = _parse_can_send_email(d.pop("can_send_email", UNSET))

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

        def _parse_detail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail_url = _parse_detail_url(d.pop("detail_url", UNSET))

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

        def _parse_invoice_from_email_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_from_email_display = _parse_invoice_from_email_display(
            d.pop("invoice_from_email_display", UNSET)
        )

        def _parse_invoice_from_name_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_from_name_display = _parse_invoice_from_name_display(
            d.pop("invoice_from_name_display", UNSET)
        )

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

        def _parse_invoice_reply_to_email_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_reply_to_email_display = _parse_invoice_reply_to_email_display(
            d.pop("invoice_reply_to_email_display", UNSET)
        )

        def _parse_language(
            data: object,
        ) -> (
            BaseQuoteLanguageType1
            | BaseQuoteLanguageType2Type1
            | BaseQuoteLanguageType3Type1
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
                language_type_1 = BaseQuoteLanguageType1(data)

                return language_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_2_type_1 = BaseQuoteLanguageType2Type1(data)

                return language_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_3_type_1 = BaseQuoteLanguageType3Type1(data)

                return language_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                BaseQuoteLanguageType1
                | BaseQuoteLanguageType2Type1
                | BaseQuoteLanguageType3Type1
                | None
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

        def _parse_project_invoicing_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_invoicing_url = _parse_project_invoicing_url(d.pop("project_invoicing_url", UNSET))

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

        def _parse_show_client_vat_id(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_client_vat_id = _parse_show_client_vat_id(d.pop("show_client_vat_id", UNSET))

        def _parse_smtp_setting(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        smtp_setting = _parse_smtp_setting(d.pop("smtp_setting", UNSET))

        def _parse_smtp_setting_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        smtp_setting_display = _parse_smtp_setting_display(d.pop("smtp_setting_display", UNSET))

        _status = d.pop("status", UNSET)
        status: BaseQuoteStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BaseQuoteStatus(_status)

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
        type_: BaseQuoteType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = BaseQuoteType(_type_)

        def _parse_type_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display = _parse_type_display(d.pop("type_display", UNSET))

        def _parse_zip_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zip_code = _parse_zip_code(d.pop("zip_code", UNSET))

        def _parse_is_archived(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_archived = _parse_is_archived(d.pop("is_archived", UNSET))

        def _parse_client_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_name = _parse_client_name(d.pop("client_name", UNSET))

        def _parse_client_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_email = _parse_client_email(d.pop("client_email", UNSET))

        def _parse_client_currency_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_currency_name = _parse_client_currency_name(d.pop("client_currency_name", UNSET))

        base_quote = cls(
            absolute_url=absolute_url,
            additional_text=additional_text,
            bank=bank,
            bank_display=bank_display,
            base_currency=base_currency,
            base_currency_name=base_currency_name,
            base_currency_symbol=base_currency_symbol,
            can_send_email=can_send_email,
            client=client,
            client_currency=client_currency,
            currency_rate=currency_rate,
            default_client_fee_pct=default_client_fee_pct,
            detail_url=detail_url,
            font_size=font_size,
            footer_text=footer_text,
            header_text=header_text,
            insource_team=insource_team,
            insource_team_display=insource_team_display,
            invoice_date=invoice_date,
            invoice_email_bcc=invoice_email_bcc,
            invoice_email_body=invoice_email_body,
            invoice_email_cc=invoice_email_cc,
            invoice_email_from=invoice_email_from,
            invoice_email_subject=invoice_email_subject,
            invoice_email_template=invoice_email_template,
            invoice_email_to=invoice_email_to,
            invoice_from_email_display=invoice_from_email_display,
            invoice_from_name_display=invoice_from_name_display,
            invoice_line_padding=invoice_line_padding,
            invoice_name_from=invoice_name_from,
            invoice_reply_to_email_display=invoice_reply_to_email_display,
            language=language,
            margin_left=margin_left,
            margin_right=margin_right,
            mission=mission,
            multi_tax_enabled=multi_tax_enabled,
            not_sent_notes=not_sent_notes,
            pdfs=pdfs,
            pdfs_urls=pdfs_urls,
            period_end_date=period_end_date,
            period_start_date=period_start_date,
            pk=pk,
            project=project,
            project_business_title=project_business_title,
            project_display=project_display,
            project_invoicing_url=project_invoicing_url,
            project_sage_id=project_sage_id,
            project_tax_rate=project_tax_rate,
            purchase_order=purchase_order,
            references=references,
            send_on_date=send_on_date,
            send_on_time=send_on_time,
            show_client_vat_id=show_client_vat_id,
            smtp_setting=smtp_setting,
            smtp_setting_display=smtp_setting_display,
            status=status,
            status_display=status_display,
            styleguide=styleguide,
            tax_codes=tax_codes,
            tax_enabled=tax_enabled,
            tax_rate=tax_rate,
            team=team,
            team_display=team_display,
            type_=type_,
            type_display=type_display,
            zip_code=zip_code,
            is_archived=is_archived,
            client_name=client_name,
            client_email=client_email,
            client_currency_name=client_currency_name,
        )

        base_quote.additional_properties = d
        return base_quote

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
