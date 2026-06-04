from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActionOrgUser")


@_attrs_define
class ActionOrgUser:
    """
    Attributes:
        id (int | None | Unset):
        display (None | str | Unset): Display name for UI purposes.
        enters_hours (bool | None | Unset):
        enters_timeoff (bool | None | Unset):
        rtt_enabled (bool | None | Unset):
        rtt_start_date (datetime.date | None | Unset):
        rtt_start_days (float | None | Unset):
        rtt_monthly_increment (float | None | Unset):
        recuperation_enabled (bool | None | Unset):
        recuperation_start_date (datetime.date | None | Unset):
        recuperation_start_days (float | None | Unset):
        recuperation_start_hours (float | None | Unset):
        recuperation_monthly_increment (float | None | Unset):
        enable_timeoff_balance_management (bool | None | Unset):
        timeoff_start_date (datetime.date | None | Unset):
        timeoff_start_days (float | None | Unset):
        timeoff_monthly_increment (float | None | Unset):
        overtime_enabled (bool | None | Unset):
        weekly_hours_limit (float | None | Unset):
        weekly_hours_overtime_limit (float | None | Unset):
        sustainable_transport_package (None | str | Unset):
        transport_package (None | str | Unset):
        deductible_meals (float | None | Unset):
        payroll_observations (None | str | Unset):
        payroll_observations_month (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    display: None | str | Unset = UNSET
    enters_hours: bool | None | Unset = UNSET
    enters_timeoff: bool | None | Unset = UNSET
    rtt_enabled: bool | None | Unset = UNSET
    rtt_start_date: datetime.date | None | Unset = UNSET
    rtt_start_days: float | None | Unset = UNSET
    rtt_monthly_increment: float | None | Unset = UNSET
    recuperation_enabled: bool | None | Unset = UNSET
    recuperation_start_date: datetime.date | None | Unset = UNSET
    recuperation_start_days: float | None | Unset = UNSET
    recuperation_start_hours: float | None | Unset = UNSET
    recuperation_monthly_increment: float | None | Unset = UNSET
    enable_timeoff_balance_management: bool | None | Unset = UNSET
    timeoff_start_date: datetime.date | None | Unset = UNSET
    timeoff_start_days: float | None | Unset = UNSET
    timeoff_monthly_increment: float | None | Unset = UNSET
    overtime_enabled: bool | None | Unset = UNSET
    weekly_hours_limit: float | None | Unset = UNSET
    weekly_hours_overtime_limit: float | None | Unset = UNSET
    sustainable_transport_package: None | str | Unset = UNSET
    transport_package: None | str | Unset = UNSET
    deductible_meals: float | None | Unset = UNSET
    payroll_observations: None | str | Unset = UNSET
    payroll_observations_month: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        enters_hours: bool | None | Unset
        if isinstance(self.enters_hours, Unset):
            enters_hours = UNSET
        else:
            enters_hours = self.enters_hours

        enters_timeoff: bool | None | Unset
        if isinstance(self.enters_timeoff, Unset):
            enters_timeoff = UNSET
        else:
            enters_timeoff = self.enters_timeoff

        rtt_enabled: bool | None | Unset
        if isinstance(self.rtt_enabled, Unset):
            rtt_enabled = UNSET
        else:
            rtt_enabled = self.rtt_enabled

        rtt_start_date: None | str | Unset
        if isinstance(self.rtt_start_date, Unset):
            rtt_start_date = UNSET
        elif isinstance(self.rtt_start_date, datetime.date):
            rtt_start_date = self.rtt_start_date.isoformat()
        else:
            rtt_start_date = self.rtt_start_date

        rtt_start_days: float | None | Unset
        if isinstance(self.rtt_start_days, Unset):
            rtt_start_days = UNSET
        else:
            rtt_start_days = self.rtt_start_days

        rtt_monthly_increment: float | None | Unset
        if isinstance(self.rtt_monthly_increment, Unset):
            rtt_monthly_increment = UNSET
        else:
            rtt_monthly_increment = self.rtt_monthly_increment

        recuperation_enabled: bool | None | Unset
        if isinstance(self.recuperation_enabled, Unset):
            recuperation_enabled = UNSET
        else:
            recuperation_enabled = self.recuperation_enabled

        recuperation_start_date: None | str | Unset
        if isinstance(self.recuperation_start_date, Unset):
            recuperation_start_date = UNSET
        elif isinstance(self.recuperation_start_date, datetime.date):
            recuperation_start_date = self.recuperation_start_date.isoformat()
        else:
            recuperation_start_date = self.recuperation_start_date

        recuperation_start_days: float | None | Unset
        if isinstance(self.recuperation_start_days, Unset):
            recuperation_start_days = UNSET
        else:
            recuperation_start_days = self.recuperation_start_days

        recuperation_start_hours: float | None | Unset
        if isinstance(self.recuperation_start_hours, Unset):
            recuperation_start_hours = UNSET
        else:
            recuperation_start_hours = self.recuperation_start_hours

        recuperation_monthly_increment: float | None | Unset
        if isinstance(self.recuperation_monthly_increment, Unset):
            recuperation_monthly_increment = UNSET
        else:
            recuperation_monthly_increment = self.recuperation_monthly_increment

        enable_timeoff_balance_management: bool | None | Unset
        if isinstance(self.enable_timeoff_balance_management, Unset):
            enable_timeoff_balance_management = UNSET
        else:
            enable_timeoff_balance_management = self.enable_timeoff_balance_management

        timeoff_start_date: None | str | Unset
        if isinstance(self.timeoff_start_date, Unset):
            timeoff_start_date = UNSET
        elif isinstance(self.timeoff_start_date, datetime.date):
            timeoff_start_date = self.timeoff_start_date.isoformat()
        else:
            timeoff_start_date = self.timeoff_start_date

        timeoff_start_days: float | None | Unset
        if isinstance(self.timeoff_start_days, Unset):
            timeoff_start_days = UNSET
        else:
            timeoff_start_days = self.timeoff_start_days

        timeoff_monthly_increment: float | None | Unset
        if isinstance(self.timeoff_monthly_increment, Unset):
            timeoff_monthly_increment = UNSET
        else:
            timeoff_monthly_increment = self.timeoff_monthly_increment

        overtime_enabled: bool | None | Unset
        if isinstance(self.overtime_enabled, Unset):
            overtime_enabled = UNSET
        else:
            overtime_enabled = self.overtime_enabled

        weekly_hours_limit: float | None | Unset
        if isinstance(self.weekly_hours_limit, Unset):
            weekly_hours_limit = UNSET
        else:
            weekly_hours_limit = self.weekly_hours_limit

        weekly_hours_overtime_limit: float | None | Unset
        if isinstance(self.weekly_hours_overtime_limit, Unset):
            weekly_hours_overtime_limit = UNSET
        else:
            weekly_hours_overtime_limit = self.weekly_hours_overtime_limit

        sustainable_transport_package: None | str | Unset
        if isinstance(self.sustainable_transport_package, Unset):
            sustainable_transport_package = UNSET
        else:
            sustainable_transport_package = self.sustainable_transport_package

        transport_package: None | str | Unset
        if isinstance(self.transport_package, Unset):
            transport_package = UNSET
        else:
            transport_package = self.transport_package

        deductible_meals: float | None | Unset
        if isinstance(self.deductible_meals, Unset):
            deductible_meals = UNSET
        else:
            deductible_meals = self.deductible_meals

        payroll_observations: None | str | Unset
        if isinstance(self.payroll_observations, Unset):
            payroll_observations = UNSET
        else:
            payroll_observations = self.payroll_observations

        payroll_observations_month: None | str | Unset
        if isinstance(self.payroll_observations_month, Unset):
            payroll_observations_month = UNSET
        else:
            payroll_observations_month = self.payroll_observations_month

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if display is not UNSET:
            field_dict["display"] = display
        if enters_hours is not UNSET:
            field_dict["enters_hours"] = enters_hours
        if enters_timeoff is not UNSET:
            field_dict["enters_timeoff"] = enters_timeoff
        if rtt_enabled is not UNSET:
            field_dict["rtt_enabled"] = rtt_enabled
        if rtt_start_date is not UNSET:
            field_dict["rtt_start_date"] = rtt_start_date
        if rtt_start_days is not UNSET:
            field_dict["rtt_start_days"] = rtt_start_days
        if rtt_monthly_increment is not UNSET:
            field_dict["rtt_monthly_increment"] = rtt_monthly_increment
        if recuperation_enabled is not UNSET:
            field_dict["recuperation_enabled"] = recuperation_enabled
        if recuperation_start_date is not UNSET:
            field_dict["recuperation_start_date"] = recuperation_start_date
        if recuperation_start_days is not UNSET:
            field_dict["recuperation_start_days"] = recuperation_start_days
        if recuperation_start_hours is not UNSET:
            field_dict["recuperation_start_hours"] = recuperation_start_hours
        if recuperation_monthly_increment is not UNSET:
            field_dict["recuperation_monthly_increment"] = recuperation_monthly_increment
        if enable_timeoff_balance_management is not UNSET:
            field_dict["enable_timeoff_balance_management"] = enable_timeoff_balance_management
        if timeoff_start_date is not UNSET:
            field_dict["timeoff_start_date"] = timeoff_start_date
        if timeoff_start_days is not UNSET:
            field_dict["timeoff_start_days"] = timeoff_start_days
        if timeoff_monthly_increment is not UNSET:
            field_dict["timeoff_monthly_increment"] = timeoff_monthly_increment
        if overtime_enabled is not UNSET:
            field_dict["overtime_enabled"] = overtime_enabled
        if weekly_hours_limit is not UNSET:
            field_dict["weekly_hours_limit"] = weekly_hours_limit
        if weekly_hours_overtime_limit is not UNSET:
            field_dict["weekly_hours_overtime_limit"] = weekly_hours_overtime_limit
        if sustainable_transport_package is not UNSET:
            field_dict["sustainable_transport_package"] = sustainable_transport_package
        if transport_package is not UNSET:
            field_dict["transport_package"] = transport_package
        if deductible_meals is not UNSET:
            field_dict["deductible_meals"] = deductible_meals
        if payroll_observations is not UNSET:
            field_dict["payroll_observations"] = payroll_observations
        if payroll_observations_month is not UNSET:
            field_dict["payroll_observations_month"] = payroll_observations_month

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

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_enters_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enters_hours = _parse_enters_hours(d.pop("enters_hours", UNSET))

        def _parse_enters_timeoff(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enters_timeoff = _parse_enters_timeoff(d.pop("enters_timeoff", UNSET))

        def _parse_rtt_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        rtt_enabled = _parse_rtt_enabled(d.pop("rtt_enabled", UNSET))

        def _parse_rtt_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rtt_start_date_type_0 = datetime.date.fromisoformat(data)

                return rtt_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        rtt_start_date = _parse_rtt_start_date(d.pop("rtt_start_date", UNSET))

        def _parse_rtt_start_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rtt_start_days = _parse_rtt_start_days(d.pop("rtt_start_days", UNSET))

        def _parse_rtt_monthly_increment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rtt_monthly_increment = _parse_rtt_monthly_increment(d.pop("rtt_monthly_increment", UNSET))

        def _parse_recuperation_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        recuperation_enabled = _parse_recuperation_enabled(d.pop("recuperation_enabled", UNSET))

        def _parse_recuperation_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                recuperation_start_date_type_0 = datetime.date.fromisoformat(data)

                return recuperation_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        recuperation_start_date = _parse_recuperation_start_date(
            d.pop("recuperation_start_date", UNSET)
        )

        def _parse_recuperation_start_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recuperation_start_days = _parse_recuperation_start_days(
            d.pop("recuperation_start_days", UNSET)
        )

        def _parse_recuperation_start_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recuperation_start_hours = _parse_recuperation_start_hours(
            d.pop("recuperation_start_hours", UNSET)
        )

        def _parse_recuperation_monthly_increment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recuperation_monthly_increment = _parse_recuperation_monthly_increment(
            d.pop("recuperation_monthly_increment", UNSET)
        )

        def _parse_enable_timeoff_balance_management(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_timeoff_balance_management = _parse_enable_timeoff_balance_management(
            d.pop("enable_timeoff_balance_management", UNSET)
        )

        def _parse_timeoff_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                timeoff_start_date_type_0 = datetime.date.fromisoformat(data)

                return timeoff_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        timeoff_start_date = _parse_timeoff_start_date(d.pop("timeoff_start_date", UNSET))

        def _parse_timeoff_start_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        timeoff_start_days = _parse_timeoff_start_days(d.pop("timeoff_start_days", UNSET))

        def _parse_timeoff_monthly_increment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        timeoff_monthly_increment = _parse_timeoff_monthly_increment(
            d.pop("timeoff_monthly_increment", UNSET)
        )

        def _parse_overtime_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        overtime_enabled = _parse_overtime_enabled(d.pop("overtime_enabled", UNSET))

        def _parse_weekly_hours_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        weekly_hours_limit = _parse_weekly_hours_limit(d.pop("weekly_hours_limit", UNSET))

        def _parse_weekly_hours_overtime_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        weekly_hours_overtime_limit = _parse_weekly_hours_overtime_limit(
            d.pop("weekly_hours_overtime_limit", UNSET)
        )

        def _parse_sustainable_transport_package(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sustainable_transport_package = _parse_sustainable_transport_package(
            d.pop("sustainable_transport_package", UNSET)
        )

        def _parse_transport_package(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transport_package = _parse_transport_package(d.pop("transport_package", UNSET))

        def _parse_deductible_meals(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        deductible_meals = _parse_deductible_meals(d.pop("deductible_meals", UNSET))

        def _parse_payroll_observations(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payroll_observations = _parse_payroll_observations(d.pop("payroll_observations", UNSET))

        def _parse_payroll_observations_month(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payroll_observations_month = _parse_payroll_observations_month(
            d.pop("payroll_observations_month", UNSET)
        )

        action_org_user = cls(
            id=id,
            display=display,
            enters_hours=enters_hours,
            enters_timeoff=enters_timeoff,
            rtt_enabled=rtt_enabled,
            rtt_start_date=rtt_start_date,
            rtt_start_days=rtt_start_days,
            rtt_monthly_increment=rtt_monthly_increment,
            recuperation_enabled=recuperation_enabled,
            recuperation_start_date=recuperation_start_date,
            recuperation_start_days=recuperation_start_days,
            recuperation_start_hours=recuperation_start_hours,
            recuperation_monthly_increment=recuperation_monthly_increment,
            enable_timeoff_balance_management=enable_timeoff_balance_management,
            timeoff_start_date=timeoff_start_date,
            timeoff_start_days=timeoff_start_days,
            timeoff_monthly_increment=timeoff_monthly_increment,
            overtime_enabled=overtime_enabled,
            weekly_hours_limit=weekly_hours_limit,
            weekly_hours_overtime_limit=weekly_hours_overtime_limit,
            sustainable_transport_package=sustainable_transport_package,
            transport_package=transport_package,
            deductible_meals=deductible_meals,
            payroll_observations=payroll_observations,
            payroll_observations_month=payroll_observations_month,
        )

        action_org_user.additional_properties = d
        return action_org_user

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
