from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.patched_time_off_request_request_is_validated import (
    PatchedTimeOffRequestRequestIsValidated,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedTimeOffRequestRequest")


@_attrs_define
class PatchedTimeOffRequestRequest:
    """Main serializer used in existing code, inheriting both balance and timeoff request logic.

    Attributes:
        end_date (datetime.date | None | Unset):
        end_date_is_half (bool | None | Unset):
        is_draft (bool | None | Unset):
        is_paid (bool | None | Unset):
        is_recuperation (bool | None | Unset):
        is_rtt (bool | None | Unset):
        is_treated (bool | None | Unset):
        is_uncounted (bool | None | Unset):
        is_validated (PatchedTimeOffRequestRequestIsValidated | Unset): * `` - Aucun
            * `Y` - Validé
            * `N` - Refusé
        manual_days_paid (bool | None | Unset):
        notes (None | str | Unset):
        orguser (int | None | Unset):
        paid_days (float | None | Unset):
        start_date (datetime.date | None | Unset):
        start_date_is_half (bool | None | Unset):
        type_ (int | None | Unset):
        unpaid_days (float | None | Unset):
        validation_notes (None | str | Unset):
        rtt_days (float | None | Unset):
        rtt_hours (float | None | Unset):
        recuperation_days (float | None | Unset):
        recuperation_hours (float | None | Unset):
    """

    end_date: datetime.date | None | Unset = UNSET
    end_date_is_half: bool | None | Unset = UNSET
    is_draft: bool | None | Unset = UNSET
    is_paid: bool | None | Unset = UNSET
    is_recuperation: bool | None | Unset = UNSET
    is_rtt: bool | None | Unset = UNSET
    is_treated: bool | None | Unset = UNSET
    is_uncounted: bool | None | Unset = UNSET
    is_validated: PatchedTimeOffRequestRequestIsValidated | Unset = UNSET
    manual_days_paid: bool | None | Unset = UNSET
    notes: None | str | Unset = UNSET
    orguser: int | None | Unset = UNSET
    paid_days: float | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    start_date_is_half: bool | None | Unset = UNSET
    type_: int | None | Unset = UNSET
    unpaid_days: float | None | Unset = UNSET
    validation_notes: None | str | Unset = UNSET
    rtt_days: float | None | Unset = UNSET
    rtt_hours: float | None | Unset = UNSET
    recuperation_days: float | None | Unset = UNSET
    recuperation_hours: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        paid_days: float | None | Unset
        if isinstance(self.paid_days, Unset):
            paid_days = UNSET
        else:
            paid_days = self.paid_days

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

        type_: int | None | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        unpaid_days: float | None | Unset
        if isinstance(self.unpaid_days, Unset):
            unpaid_days = UNSET
        else:
            unpaid_days = self.unpaid_days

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if end_date_is_half is not UNSET:
            field_dict["end_date_is_half"] = end_date_is_half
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
        if manual_days_paid is not UNSET:
            field_dict["manual_days_paid"] = manual_days_paid
        if notes is not UNSET:
            field_dict["notes"] = notes
        if orguser is not UNSET:
            field_dict["orguser"] = orguser
        if paid_days is not UNSET:
            field_dict["paid_days"] = paid_days
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if start_date_is_half is not UNSET:
            field_dict["start_date_is_half"] = start_date_is_half
        if type_ is not UNSET:
            field_dict["type"] = type_
        if unpaid_days is not UNSET:
            field_dict["unpaid_days"] = unpaid_days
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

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
        is_validated: PatchedTimeOffRequestRequestIsValidated | Unset
        if isinstance(_is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = PatchedTimeOffRequestRequestIsValidated(_is_validated)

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

        def _parse_paid_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        paid_days = _parse_paid_days(d.pop("paid_days", UNSET))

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

        def _parse_type_(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_unpaid_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unpaid_days = _parse_unpaid_days(d.pop("unpaid_days", UNSET))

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

        patched_time_off_request_request = cls(
            end_date=end_date,
            end_date_is_half=end_date_is_half,
            is_draft=is_draft,
            is_paid=is_paid,
            is_recuperation=is_recuperation,
            is_rtt=is_rtt,
            is_treated=is_treated,
            is_uncounted=is_uncounted,
            is_validated=is_validated,
            manual_days_paid=manual_days_paid,
            notes=notes,
            orguser=orguser,
            paid_days=paid_days,
            start_date=start_date,
            start_date_is_half=start_date_is_half,
            type_=type_,
            unpaid_days=unpaid_days,
            validation_notes=validation_notes,
            rtt_days=rtt_days,
            rtt_hours=rtt_hours,
            recuperation_days=recuperation_days,
            recuperation_hours=recuperation_hours,
        )

        patched_time_off_request_request.additional_properties = d
        return patched_time_off_request_request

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
