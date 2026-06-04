from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.patched_base_quote_request_language_type_1 import PatchedBaseQuoteRequestLanguageType1
from ..models.patched_base_quote_request_language_type_2_type_1 import (
    PatchedBaseQuoteRequestLanguageType2Type1,
)
from ..models.patched_base_quote_request_language_type_3_type_1 import (
    PatchedBaseQuoteRequestLanguageType3Type1,
)
from ..models.patched_base_quote_request_status import PatchedBaseQuoteRequestStatus
from ..models.patched_base_quote_request_type import PatchedBaseQuoteRequestType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedBaseQuoteRequest")


@_attrs_define
class PatchedBaseQuoteRequest:
    """
    Attributes:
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
        language (None | PatchedBaseQuoteRequestLanguageType1 | PatchedBaseQuoteRequestLanguageType2Type1 |
            PatchedBaseQuoteRequestLanguageType3Type1 | Unset): * `fr` - Français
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
        show_client_vat_id (bool | None | Unset):
        smtp_setting (int | None | Unset):
        status (PatchedBaseQuoteRequestStatus | Unset): * `draft` - Brouillon
            * `valid` - Validé
            * `sent` - Envoyé
            * `approved` - Approuvée
            * `rejected` - Rejeté
        styleguide (int | None | Unset):
        tax_enabled (bool | None | Unset):
        tax_rate (float | None | Unset):
        team (int | None | Unset):
        type_ (PatchedBaseQuoteRequestType | Unset): * `1` - Production
            * `2` - Heures
            * `3` - Autre
        zip_code (None | str | Unset):
        is_archived (bool | None | Unset):
    """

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
        | PatchedBaseQuoteRequestLanguageType1
        | PatchedBaseQuoteRequestLanguageType2Type1
        | PatchedBaseQuoteRequestLanguageType3Type1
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
    show_client_vat_id: bool | None | Unset = UNSET
    smtp_setting: int | None | Unset = UNSET
    status: PatchedBaseQuoteRequestStatus | Unset = UNSET
    styleguide: int | None | Unset = UNSET
    tax_enabled: bool | None | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    team: int | None | Unset = UNSET
    type_: PatchedBaseQuoteRequestType | Unset = UNSET
    zip_code: None | str | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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
            isinstance(self.language, PatchedBaseQuoteRequestLanguageType1)
            or isinstance(self.language, PatchedBaseQuoteRequestLanguageType2Type1)
            or isinstance(self.language, PatchedBaseQuoteRequestLanguageType3Type1)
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

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        styleguide: int | None | Unset
        if isinstance(self.styleguide, Unset):
            styleguide = UNSET
        else:
            styleguide = self.styleguide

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

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        if show_client_vat_id is not UNSET:
            field_dict["show_client_vat_id"] = show_client_vat_id
        if smtp_setting is not UNSET:
            field_dict["smtp_setting"] = smtp_setting
        if status is not UNSET:
            field_dict["status"] = status
        if styleguide is not UNSET:
            field_dict["styleguide"] = styleguide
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
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived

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
            | PatchedBaseQuoteRequestLanguageType1
            | PatchedBaseQuoteRequestLanguageType2Type1
            | PatchedBaseQuoteRequestLanguageType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_1 = PatchedBaseQuoteRequestLanguageType1(data)

                return language_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_2_type_1 = PatchedBaseQuoteRequestLanguageType2Type1(data)

                return language_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                language_type_3_type_1 = PatchedBaseQuoteRequestLanguageType3Type1(data)

                return language_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PatchedBaseQuoteRequestLanguageType1
                | PatchedBaseQuoteRequestLanguageType2Type1
                | PatchedBaseQuoteRequestLanguageType3Type1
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

        _status = d.pop("status", UNSET)
        status: PatchedBaseQuoteRequestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PatchedBaseQuoteRequestStatus(_status)

        def _parse_styleguide(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        styleguide = _parse_styleguide(d.pop("styleguide", UNSET))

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
        type_: PatchedBaseQuoteRequestType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PatchedBaseQuoteRequestType(_type_)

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

        patched_base_quote_request = cls(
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
            show_client_vat_id=show_client_vat_id,
            smtp_setting=smtp_setting,
            status=status,
            styleguide=styleguide,
            tax_enabled=tax_enabled,
            tax_rate=tax_rate,
            team=team,
            type_=type_,
            zip_code=zip_code,
            is_archived=is_archived,
        )

        patched_base_quote_request.additional_properties = d
        return patched_base_quote_request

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
