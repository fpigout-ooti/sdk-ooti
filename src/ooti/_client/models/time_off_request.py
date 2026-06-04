from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.time_off_request_is_validated import TimeOffRequestIsValidated
from ..types import UNSET, Unset

T = TypeVar("T", bound="TimeOffRequest")


@_attrs_define
class TimeOffRequest:
    """Main serializer used in existing code, inheriting both balance and timeoff request logic.

    Attributes:
        api_url (None | str | Unset):
        can_delete (None | str | Unset):
        can_update (None | str | Unset):
        color (None | str | Unset):
        comments_count (None | str | Unset):
        created_by_display (None | str | Unset):
        end_date (datetime.date | None | Unset):
        end_date_is_half (bool | None | Unset):
        first_name (None | str | Unset):
        id (int | None | Unset):
        is_draft (bool | None | Unset):
        is_paid (bool | None | Unset):
        is_recuperation (bool | None | Unset):
        is_rtt (bool | None | Unset):
        is_treated (bool | None | Unset):
        is_uncounted (bool | None | Unset):
        is_validated (TimeOffRequestIsValidated | Unset): * `` - Aucun
            * `Y` - Validé
            * `N` - Refusé
        last_name (None | str | Unset):
        manual_days_paid (bool | None | Unset):
        notes (None | str | Unset):
        orguser (int | None | Unset):
        orguser_display (None | str | Unset):
        orguser_photo (None | str | Unset):
        orguser_weekly_hours_limit (None | str | Unset):
        paid_days (float | None | Unset):
        print_url (None | str | Unset):
        requested_on (datetime.date | None | Unset):
        start_date (datetime.date | None | Unset):
        start_date_is_half (bool | None | Unset):
        total_days (float | None | Unset):
        type_ (int | None | Unset):
        type_display (None | str | Unset):
        type_display_en (None | str | Unset):
        type_display_fr (None | str | Unset):
        unpaid_days (float | None | Unset):
        validated_by_display (None | str | Unset):
        validation_notes (None | str | Unset):
        rtt_days (float | None | Unset):
        rtt_hours (float | None | Unset):
        recuperation_days (float | None | Unset):
        recuperation_hours (float | None | Unset):
        recuperation_balance (None | str | Unset):
        rtt_balance (None | str | Unset):
        timeoff_balance (None | str | Unset):
    """

    api_url: None | str | Unset = UNSET
    can_delete: None | str | Unset = UNSET
    can_update: None | str | Unset = UNSET
    color: None | str | Unset = UNSET
    comments_count: None | str | Unset = UNSET
    created_by_display: None | str | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    end_date_is_half: bool | None | Unset = UNSET
    first_name: None | str | Unset = UNSET
    id: int | None | Unset = UNSET
    is_draft: bool | None | Unset = UNSET
    is_paid: bool | None | Unset = UNSET
    is_recuperation: bool | None | Unset = UNSET
    is_rtt: bool | None | Unset = UNSET
    is_treated: bool | None | Unset = UNSET
    is_uncounted: bool | None | Unset = UNSET
    is_validated: TimeOffRequestIsValidated | Unset = UNSET
    last_name: None | str | Unset = UNSET
    manual_days_paid: bool | None | Unset = UNSET
    notes: None | str | Unset = UNSET
    orguser: int | None | Unset = UNSET
    orguser_display: None | str | Unset = UNSET
    orguser_photo: None | str | Unset = UNSET
    orguser_weekly_hours_limit: None | str | Unset = UNSET
    paid_days: float | None | Unset = UNSET
    print_url: None | str | Unset = UNSET
    requested_on: datetime.date | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    start_date_is_half: bool | None | Unset = UNSET
    total_days: float | None | Unset = UNSET
    type_: int | None | Unset = UNSET
    type_display: None | str | Unset = UNSET
    type_display_en: None | str | Unset = UNSET
    type_display_fr: None | str | Unset = UNSET
    unpaid_days: float | None | Unset = UNSET
    validated_by_display: None | str | Unset = UNSET
    validation_notes: None | str | Unset = UNSET
    rtt_days: float | None | Unset = UNSET
    rtt_hours: float | None | Unset = UNSET
    recuperation_days: float | None | Unset = UNSET
    recuperation_hours: float | None | Unset = UNSET
    recuperation_balance: None | str | Unset = UNSET
    rtt_balance: None | str | Unset = UNSET
    timeoff_balance: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        can_delete: None | str | Unset
        if isinstance(self.can_delete, Unset):
            can_delete = UNSET
        else:
            can_delete = self.can_delete

        can_update: None | str | Unset
        if isinstance(self.can_update, Unset):
            can_update = UNSET
        else:
            can_update = self.can_update

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        comments_count: None | str | Unset
        if isinstance(self.comments_count, Unset):
            comments_count = UNSET
        else:
            comments_count = self.comments_count

        created_by_display: None | str | Unset
        if isinstance(self.created_by_display, Unset):
            created_by_display = UNSET
        else:
            created_by_display = self.created_by_display

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        end_date_is_half: bool | None | Unset
        if isinstance(self.end_date_is_half, Unset):
            end_date_is_half = UNSET
        else:
            end_date_is_half = self.end_date_is_half

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        is_draft: bool | None | Unset
        if isinstance(self.is_draft, Unset):
            is_draft = UNSET
        else:
            is_draft = self.is_draft

        is_paid: bool | None | Unset
        if isinstance(self.is_paid, Unset):
            is_paid = UNSET
        else:
            is_paid = self.is_paid

        is_recuperation: bool | None | Unset
        if isinstance(self.is_recuperation, Unset):
            is_recuperation = UNSET
        else:
            is_recuperation = self.is_recuperation

        is_rtt: bool | None | Unset
        if isinstance(self.is_rtt, Unset):
            is_rtt = UNSET
        else:
            is_rtt = self.is_rtt

        is_treated: bool | None | Unset
        if isinstance(self.is_treated, Unset):
            is_treated = UNSET
        else:
            is_treated = self.is_treated

        is_uncounted: bool | None | Unset
        if isinstance(self.is_uncounted, Unset):
            is_uncounted = UNSET
        else:
            is_uncounted = self.is_uncounted

        is_validated: str | Unset = UNSET
        if not isinstance(self.is_validated, Unset):
            is_validated = self.is_validated.value

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

        manual_days_paid: bool | None | Unset
        if isinstance(self.manual_days_paid, Unset):
            manual_days_paid = UNSET
        else:
            manual_days_paid = self.manual_days_paid

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        orguser: int | None | Unset
        if isinstance(self.orguser, Unset):
            orguser = UNSET
        else:
            orguser = self.orguser

        orguser_display: None | str | Unset
        if isinstance(self.orguser_display, Unset):
            orguser_display = UNSET
        else:
            orguser_display = self.orguser_display

        orguser_photo: None | str | Unset
        if isinstance(self.orguser_photo, Unset):
            orguser_photo = UNSET
        else:
            orguser_photo = self.orguser_photo

        orguser_weekly_hours_limit: None | str | Unset
        if isinstance(self.orguser_weekly_hours_limit, Unset):
            orguser_weekly_hours_limit = UNSET
        else:
            orguser_weekly_hours_limit = self.orguser_weekly_hours_limit

        paid_days: float | None | Unset
        if isinstance(self.paid_days, Unset):
            paid_days = UNSET
        else:
            paid_days = self.paid_days

        print_url: None | str | Unset
        if isinstance(self.print_url, Unset):
            print_url = UNSET
        else:
            print_url = self.print_url

        requested_on: None | str | Unset
        if isinstance(self.requested_on, Unset):
            requested_on = UNSET
        elif isinstance(self.requested_on, datetime.date):
            requested_on = self.requested_on.isoformat()
        else:
            requested_on = self.requested_on

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        start_date_is_half: bool | None | Unset
        if isinstance(self.start_date_is_half, Unset):
            start_date_is_half = UNSET
        else:
            start_date_is_half = self.start_date_is_half

        total_days: float | None | Unset
        if isinstance(self.total_days, Unset):
            total_days = UNSET
        else:
            total_days = self.total_days

        type_: int | None | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        type_display: None | str | Unset
        if isinstance(self.type_display, Unset):
            type_display = UNSET
        else:
            type_display = self.type_display

        type_display_en: None | str | Unset
        if isinstance(self.type_display_en, Unset):
            type_display_en = UNSET
        else:
            type_display_en = self.type_display_en

        type_display_fr: None | str | Unset
        if isinstance(self.type_display_fr, Unset):
            type_display_fr = UNSET
        else:
            type_display_fr = self.type_display_fr

        unpaid_days: float | None | Unset
        if isinstance(self.unpaid_days, Unset):
            unpaid_days = UNSET
        else:
            unpaid_days = self.unpaid_days

        validated_by_display: None | str | Unset
        if isinstance(self.validated_by_display, Unset):
            validated_by_display = UNSET
        else:
            validated_by_display = self.validated_by_display

        validation_notes: None | str | Unset
        if isinstance(self.validation_notes, Unset):
            validation_notes = UNSET
        else:
            validation_notes = self.validation_notes

        rtt_days: float | None | Unset
        if isinstance(self.rtt_days, Unset):
            rtt_days = UNSET
        else:
            rtt_days = self.rtt_days

        rtt_hours: float | None | Unset
        if isinstance(self.rtt_hours, Unset):
            rtt_hours = UNSET
        else:
            rtt_hours = self.rtt_hours

        recuperation_days: float | None | Unset
        if isinstance(self.recuperation_days, Unset):
            recuperation_days = UNSET
        else:
            recuperation_days = self.recuperation_days

        recuperation_hours: float | None | Unset
        if isinstance(self.recuperation_hours, Unset):
            recuperation_hours = UNSET
        else:
            recuperation_hours = self.recuperation_hours

        recuperation_balance: None | str | Unset
        if isinstance(self.recuperation_balance, Unset):
            recuperation_balance = UNSET
        else:
            recuperation_balance = self.recuperation_balance

        rtt_balance: None | str | Unset
        if isinstance(self.rtt_balance, Unset):
            rtt_balance = UNSET
        else:
            rtt_balance = self.rtt_balance

        timeoff_balance: None | str | Unset
        if isinstance(self.timeoff_balance, Unset):
            timeoff_balance = UNSET
        else:
            timeoff_balance = self.timeoff_balance

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if can_delete is not UNSET:
            field_dict["can_delete"] = can_delete
        if can_update is not UNSET:
            field_dict["can_update"] = can_update
        if color is not UNSET:
            field_dict["color"] = color
        if comments_count is not UNSET:
            field_dict["comments_count"] = comments_count
        if created_by_display is not UNSET:
            field_dict["created_by_display"] = created_by_display
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if end_date_is_half is not UNSET:
            field_dict["end_date_is_half"] = end_date_is_half
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if id is not UNSET:
            field_dict["id"] = id
        if is_draft is not UNSET:
            field_dict["is_draft"] = is_draft
        if is_paid is not UNSET:
            field_dict["is_paid"] = is_paid
        if is_recuperation is not UNSET:
            field_dict["is_recuperation"] = is_recuperation
        if is_rtt is not UNSET:
            field_dict["is_rtt"] = is_rtt
        if is_treated is not UNSET:
            field_dict["is_treated"] = is_treated
        if is_uncounted is not UNSET:
            field_dict["is_uncounted"] = is_uncounted
        if is_validated is not UNSET:
            field_dict["is_validated"] = is_validated
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if manual_days_paid is not UNSET:
            field_dict["manual_days_paid"] = manual_days_paid
        if notes is not UNSET:
            field_dict["notes"] = notes
        if orguser is not UNSET:
            field_dict["orguser"] = orguser
        if orguser_display is not UNSET:
            field_dict["orguser_display"] = orguser_display
        if orguser_photo is not UNSET:
            field_dict["orguser_photo"] = orguser_photo
        if orguser_weekly_hours_limit is not UNSET:
            field_dict["orguser_weekly_hours_limit"] = orguser_weekly_hours_limit
        if paid_days is not UNSET:
            field_dict["paid_days"] = paid_days
        if print_url is not UNSET:
            field_dict["print_url"] = print_url
        if requested_on is not UNSET:
            field_dict["requested_on"] = requested_on
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if start_date_is_half is not UNSET:
            field_dict["start_date_is_half"] = start_date_is_half
        if total_days is not UNSET:
            field_dict["total_days"] = total_days
        if type_ is not UNSET:
            field_dict["type"] = type_
        if type_display is not UNSET:
            field_dict["type_display"] = type_display
        if type_display_en is not UNSET:
            field_dict["type_display_en"] = type_display_en
        if type_display_fr is not UNSET:
            field_dict["type_display_fr"] = type_display_fr
        if unpaid_days is not UNSET:
            field_dict["unpaid_days"] = unpaid_days
        if validated_by_display is not UNSET:
            field_dict["validated_by_display"] = validated_by_display
        if validation_notes is not UNSET:
            field_dict["validation_notes"] = validation_notes
        if rtt_days is not UNSET:
            field_dict["rtt_days"] = rtt_days
        if rtt_hours is not UNSET:
            field_dict["rtt_hours"] = rtt_hours
        if recuperation_days is not UNSET:
            field_dict["recuperation_days"] = recuperation_days
        if recuperation_hours is not UNSET:
            field_dict["recuperation_hours"] = recuperation_hours
        if recuperation_balance is not UNSET:
            field_dict["recuperation_balance"] = recuperation_balance
        if rtt_balance is not UNSET:
            field_dict["rtt_balance"] = rtt_balance
        if timeoff_balance is not UNSET:
            field_dict["timeoff_balance"] = timeoff_balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_can_delete(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        can_delete = _parse_can_delete(d.pop("can_delete", UNSET))

        def _parse_can_update(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        can_update = _parse_can_update(d.pop("can_update", UNSET))

        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))

        def _parse_comments_count(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments_count = _parse_comments_count(d.pop("comments_count", UNSET))

        def _parse_created_by_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_display = _parse_created_by_display(d.pop("created_by_display", UNSET))

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("end_date", UNSET))

        def _parse_end_date_is_half(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        end_date_is_half = _parse_end_date_is_half(d.pop("end_date_is_half", UNSET))

        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("first_name", UNSET))

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_is_draft(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_draft = _parse_is_draft(d.pop("is_draft", UNSET))

        def _parse_is_paid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_paid = _parse_is_paid(d.pop("is_paid", UNSET))

        def _parse_is_recuperation(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_recuperation = _parse_is_recuperation(d.pop("is_recuperation", UNSET))

        def _parse_is_rtt(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_rtt = _parse_is_rtt(d.pop("is_rtt", UNSET))

        def _parse_is_treated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_treated = _parse_is_treated(d.pop("is_treated", UNSET))

        def _parse_is_uncounted(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_uncounted = _parse_is_uncounted(d.pop("is_uncounted", UNSET))

        _is_validated = d.pop("is_validated", UNSET)
        is_validated: TimeOffRequestIsValidated | Unset
        if isinstance(_is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = TimeOffRequestIsValidated(_is_validated)

        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("last_name", UNSET))

        def _parse_manual_days_paid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        manual_days_paid = _parse_manual_days_paid(d.pop("manual_days_paid", UNSET))

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        def _parse_orguser(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        orguser = _parse_orguser(d.pop("orguser", UNSET))

        def _parse_orguser_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_display = _parse_orguser_display(d.pop("orguser_display", UNSET))

        def _parse_orguser_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_photo = _parse_orguser_photo(d.pop("orguser_photo", UNSET))

        def _parse_orguser_weekly_hours_limit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_weekly_hours_limit = _parse_orguser_weekly_hours_limit(
            d.pop("orguser_weekly_hours_limit", UNSET)
        )

        def _parse_paid_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        paid_days = _parse_paid_days(d.pop("paid_days", UNSET))

        def _parse_print_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        print_url = _parse_print_url(d.pop("print_url", UNSET))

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

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("start_date", UNSET))

        def _parse_start_date_is_half(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        start_date_is_half = _parse_start_date_is_half(d.pop("start_date_is_half", UNSET))

        def _parse_total_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_days = _parse_total_days(d.pop("total_days", UNSET))

        def _parse_type_(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_type_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display = _parse_type_display(d.pop("type_display", UNSET))

        def _parse_type_display_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display_en = _parse_type_display_en(d.pop("type_display_en", UNSET))

        def _parse_type_display_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display_fr = _parse_type_display_fr(d.pop("type_display_fr", UNSET))

        def _parse_unpaid_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unpaid_days = _parse_unpaid_days(d.pop("unpaid_days", UNSET))

        def _parse_validated_by_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        validated_by_display = _parse_validated_by_display(d.pop("validated_by_display", UNSET))

        def _parse_validation_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        validation_notes = _parse_validation_notes(d.pop("validation_notes", UNSET))

        def _parse_rtt_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rtt_days = _parse_rtt_days(d.pop("rtt_days", UNSET))

        def _parse_rtt_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rtt_hours = _parse_rtt_hours(d.pop("rtt_hours", UNSET))

        def _parse_recuperation_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recuperation_days = _parse_recuperation_days(d.pop("recuperation_days", UNSET))

        def _parse_recuperation_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recuperation_hours = _parse_recuperation_hours(d.pop("recuperation_hours", UNSET))

        def _parse_recuperation_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recuperation_balance = _parse_recuperation_balance(d.pop("recuperation_balance", UNSET))

        def _parse_rtt_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rtt_balance = _parse_rtt_balance(d.pop("rtt_balance", UNSET))

        def _parse_timeoff_balance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timeoff_balance = _parse_timeoff_balance(d.pop("timeoff_balance", UNSET))

        time_off_request = cls(
            api_url=api_url,
            can_delete=can_delete,
            can_update=can_update,
            color=color,
            comments_count=comments_count,
            created_by_display=created_by_display,
            end_date=end_date,
            end_date_is_half=end_date_is_half,
            first_name=first_name,
            id=id,
            is_draft=is_draft,
            is_paid=is_paid,
            is_recuperation=is_recuperation,
            is_rtt=is_rtt,
            is_treated=is_treated,
            is_uncounted=is_uncounted,
            is_validated=is_validated,
            last_name=last_name,
            manual_days_paid=manual_days_paid,
            notes=notes,
            orguser=orguser,
            orguser_display=orguser_display,
            orguser_photo=orguser_photo,
            orguser_weekly_hours_limit=orguser_weekly_hours_limit,
            paid_days=paid_days,
            print_url=print_url,
            requested_on=requested_on,
            start_date=start_date,
            start_date_is_half=start_date_is_half,
            total_days=total_days,
            type_=type_,
            type_display=type_display,
            type_display_en=type_display_en,
            type_display_fr=type_display_fr,
            unpaid_days=unpaid_days,
            validated_by_display=validated_by_display,
            validation_notes=validation_notes,
            rtt_days=rtt_days,
            rtt_hours=rtt_hours,
            recuperation_days=recuperation_days,
            recuperation_hours=recuperation_hours,
            recuperation_balance=recuperation_balance,
            rtt_balance=rtt_balance,
            timeoff_balance=timeoff_balance,
        )

        time_off_request.additional_properties = d
        return time_off_request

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
