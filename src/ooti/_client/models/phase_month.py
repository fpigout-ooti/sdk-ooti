from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PhaseMonth")


@_attrs_define
class PhaseMonth:
    """
    Attributes:
        id (int | None | Unset):
        api_url (None | str | Unset):
        phase (int | None | Unset):
        year (int | None | Unset):
        month (int | None | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        is_past (bool | None | Unset):
        is_present (bool | None | Unset):
        is_future (bool | None | Unset):
        is_deletable (bool | None | Unset):
        is_locked (bool | None | Unset):
        mockup_pct (float | None | Unset):
        mockup_is_locked (bool | None | Unset):
        calculated_start_date (None | str | Unset):
        calculated_end_date (None | str | Unset):
        totals (None | str | Unset):
        alerts (None | str | Unset):
        pct (float | None | Unset):
        billing_pct (float | None | Unset):
        mockup_billing_pct (float | None | Unset):
        deliverable_display (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    phase: int | None | Unset = UNSET
    year: int | None | Unset = UNSET
    month: int | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    is_past: bool | None | Unset = UNSET
    is_present: bool | None | Unset = UNSET
    is_future: bool | None | Unset = UNSET
    is_deletable: bool | None | Unset = UNSET
    is_locked: bool | None | Unset = UNSET
    mockup_pct: float | None | Unset = UNSET
    mockup_is_locked: bool | None | Unset = UNSET
    calculated_start_date: None | str | Unset = UNSET
    calculated_end_date: None | str | Unset = UNSET
    totals: None | str | Unset = UNSET
    alerts: None | str | Unset = UNSET
    pct: float | None | Unset = UNSET
    billing_pct: float | None | Unset = UNSET
    mockup_billing_pct: float | None | Unset = UNSET
    deliverable_display: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        year: int | None | Unset
        if isinstance(self.year, Unset):
            year = UNSET
        else:
            year = self.year

        month: int | None | Unset
        if isinstance(self.month, Unset):
            month = UNSET
        else:
            month = self.month

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        is_past: bool | None | Unset
        if isinstance(self.is_past, Unset):
            is_past = UNSET
        else:
            is_past = self.is_past

        is_present: bool | None | Unset
        if isinstance(self.is_present, Unset):
            is_present = UNSET
        else:
            is_present = self.is_present

        is_future: bool | None | Unset
        if isinstance(self.is_future, Unset):
            is_future = UNSET
        else:
            is_future = self.is_future

        is_deletable: bool | None | Unset
        if isinstance(self.is_deletable, Unset):
            is_deletable = UNSET
        else:
            is_deletable = self.is_deletable

        is_locked: bool | None | Unset
        if isinstance(self.is_locked, Unset):
            is_locked = UNSET
        else:
            is_locked = self.is_locked

        mockup_pct: float | None | Unset
        if isinstance(self.mockup_pct, Unset):
            mockup_pct = UNSET
        else:
            mockup_pct = self.mockup_pct

        mockup_is_locked: bool | None | Unset
        if isinstance(self.mockup_is_locked, Unset):
            mockup_is_locked = UNSET
        else:
            mockup_is_locked = self.mockup_is_locked

        calculated_start_date: None | str | Unset
        if isinstance(self.calculated_start_date, Unset):
            calculated_start_date = UNSET
        else:
            calculated_start_date = self.calculated_start_date

        calculated_end_date: None | str | Unset
        if isinstance(self.calculated_end_date, Unset):
            calculated_end_date = UNSET
        else:
            calculated_end_date = self.calculated_end_date

        totals: None | str | Unset
        if isinstance(self.totals, Unset):
            totals = UNSET
        else:
            totals = self.totals

        alerts: None | str | Unset
        if isinstance(self.alerts, Unset):
            alerts = UNSET
        else:
            alerts = self.alerts

        pct: float | None | Unset
        if isinstance(self.pct, Unset):
            pct = UNSET
        else:
            pct = self.pct

        billing_pct: float | None | Unset
        if isinstance(self.billing_pct, Unset):
            billing_pct = UNSET
        else:
            billing_pct = self.billing_pct

        mockup_billing_pct: float | None | Unset
        if isinstance(self.mockup_billing_pct, Unset):
            mockup_billing_pct = UNSET
        else:
            mockup_billing_pct = self.mockup_billing_pct

        deliverable_display: None | str | Unset
        if isinstance(self.deliverable_display, Unset):
            deliverable_display = UNSET
        else:
            deliverable_display = self.deliverable_display

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if phase is not UNSET:
            field_dict["phase"] = phase
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if is_past is not UNSET:
            field_dict["is_past"] = is_past
        if is_present is not UNSET:
            field_dict["is_present"] = is_present
        if is_future is not UNSET:
            field_dict["is_future"] = is_future
        if is_deletable is not UNSET:
            field_dict["is_deletable"] = is_deletable
        if is_locked is not UNSET:
            field_dict["is_locked"] = is_locked
        if mockup_pct is not UNSET:
            field_dict["mockup_pct"] = mockup_pct
        if mockup_is_locked is not UNSET:
            field_dict["mockup_is_locked"] = mockup_is_locked
        if calculated_start_date is not UNSET:
            field_dict["calculated_start_date"] = calculated_start_date
        if calculated_end_date is not UNSET:
            field_dict["calculated_end_date"] = calculated_end_date
        if totals is not UNSET:
            field_dict["totals"] = totals
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if pct is not UNSET:
            field_dict["pct"] = pct
        if billing_pct is not UNSET:
            field_dict["billing_pct"] = billing_pct
        if mockup_billing_pct is not UNSET:
            field_dict["mockup_billing_pct"] = mockup_billing_pct
        if deliverable_display is not UNSET:
            field_dict["deliverable_display"] = deliverable_display

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))

        def _parse_year(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        year = _parse_year(d.pop("year", UNSET))

        def _parse_month(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        month = _parse_month(d.pop("month", UNSET))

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

        def _parse_is_past(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_past = _parse_is_past(d.pop("is_past", UNSET))

        def _parse_is_present(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_present = _parse_is_present(d.pop("is_present", UNSET))

        def _parse_is_future(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_future = _parse_is_future(d.pop("is_future", UNSET))

        def _parse_is_deletable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_deletable = _parse_is_deletable(d.pop("is_deletable", UNSET))

        def _parse_is_locked(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_locked = _parse_is_locked(d.pop("is_locked", UNSET))

        def _parse_mockup_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mockup_pct = _parse_mockup_pct(d.pop("mockup_pct", UNSET))

        def _parse_mockup_is_locked(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mockup_is_locked = _parse_mockup_is_locked(d.pop("mockup_is_locked", UNSET))

        def _parse_calculated_start_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        calculated_start_date = _parse_calculated_start_date(d.pop("calculated_start_date", UNSET))

        def _parse_calculated_end_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        calculated_end_date = _parse_calculated_end_date(d.pop("calculated_end_date", UNSET))

        def _parse_totals(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        totals = _parse_totals(d.pop("totals", UNSET))

        def _parse_alerts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alerts = _parse_alerts(d.pop("alerts", UNSET))

        def _parse_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pct = _parse_pct(d.pop("pct", UNSET))

        def _parse_billing_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        billing_pct = _parse_billing_pct(d.pop("billing_pct", UNSET))

        def _parse_mockup_billing_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mockup_billing_pct = _parse_mockup_billing_pct(d.pop("mockup_billing_pct", UNSET))

        def _parse_deliverable_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deliverable_display = _parse_deliverable_display(d.pop("deliverable_display", UNSET))

        phase_month = cls(
            id=id,
            api_url=api_url,
            phase=phase,
            year=year,
            month=month,
            start_date=start_date,
            end_date=end_date,
            is_past=is_past,
            is_present=is_present,
            is_future=is_future,
            is_deletable=is_deletable,
            is_locked=is_locked,
            mockup_pct=mockup_pct,
            mockup_is_locked=mockup_is_locked,
            calculated_start_date=calculated_start_date,
            calculated_end_date=calculated_end_date,
            totals=totals,
            alerts=alerts,
            pct=pct,
            billing_pct=billing_pct,
            mockup_billing_pct=mockup_billing_pct,
            deliverable_display=deliverable_display,
        )

        phase_month.additional_properties = d
        return phase_month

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
