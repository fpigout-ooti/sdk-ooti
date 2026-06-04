from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.patched_profile_input_request_locale import PatchedProfileInputRequestLocale
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedProfileInputRequest")


@_attrs_define
class PatchedProfileInputRequest:
    """Serializer for profile update operations.

    Attributes:
        selected_org (int | None | Unset):
        selected_team (int | None | Unset):
        signup_completed (bool | None | Unset):
        locale (PatchedProfileInputRequestLocale | Unset): * `fr` - Français
            * `en` - Anglais
            * `it` - Italien
            * `es` - Espagnol
            * `pt` - Portugais
            * `nl` - Hollandais
            * `de` - Allemand
            * `pt-BR` - Portuguese (Brazil)
        timezone (None | str | Unset):
        is_beta (bool | None | Unset):
        show_financials (bool | None | Unset):
        show_invoicing (bool | None | Unset):
        show_timeline (bool | None | Unset):
        show_sidemenu (bool | None | Unset):
        show_before_tax (bool | None | Unset):
        pipelines_preference_list (bool | None | Unset):
        orgusers_preference_list (bool | None | Unset):
        posts_preference_list (bool | None | Unset):
        tasks_preference_list (bool | None | Unset):
        phase_months_preference_table (bool | None | Unset):
        two_factors_auth_activated (bool | None | Unset):
        two_factors_auth_verified (bool | None | Unset):
    """

    selected_org: int | None | Unset = UNSET
    selected_team: int | None | Unset = UNSET
    signup_completed: bool | None | Unset = UNSET
    locale: PatchedProfileInputRequestLocale | Unset = UNSET
    timezone: None | str | Unset = UNSET
    is_beta: bool | None | Unset = UNSET
    show_financials: bool | None | Unset = UNSET
    show_invoicing: bool | None | Unset = UNSET
    show_timeline: bool | None | Unset = UNSET
    show_sidemenu: bool | None | Unset = UNSET
    show_before_tax: bool | None | Unset = UNSET
    pipelines_preference_list: bool | None | Unset = UNSET
    orgusers_preference_list: bool | None | Unset = UNSET
    posts_preference_list: bool | None | Unset = UNSET
    tasks_preference_list: bool | None | Unset = UNSET
    phase_months_preference_table: bool | None | Unset = UNSET
    two_factors_auth_activated: bool | None | Unset = UNSET
    two_factors_auth_verified: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        selected_org: int | None | Unset
        if isinstance(self.selected_org, Unset):
            selected_org = UNSET
        else:
            selected_org = self.selected_org

        selected_team: int | None | Unset
        if isinstance(self.selected_team, Unset):
            selected_team = UNSET
        else:
            selected_team = self.selected_team

        signup_completed: bool | None | Unset
        if isinstance(self.signup_completed, Unset):
            signup_completed = UNSET
        else:
            signup_completed = self.signup_completed

        locale: str | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale.value

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        is_beta: bool | None | Unset
        if isinstance(self.is_beta, Unset):
            is_beta = UNSET
        else:
            is_beta = self.is_beta

        show_financials: bool | None | Unset
        if isinstance(self.show_financials, Unset):
            show_financials = UNSET
        else:
            show_financials = self.show_financials

        show_invoicing: bool | None | Unset
        if isinstance(self.show_invoicing, Unset):
            show_invoicing = UNSET
        else:
            show_invoicing = self.show_invoicing

        show_timeline: bool | None | Unset
        if isinstance(self.show_timeline, Unset):
            show_timeline = UNSET
        else:
            show_timeline = self.show_timeline

        show_sidemenu: bool | None | Unset
        if isinstance(self.show_sidemenu, Unset):
            show_sidemenu = UNSET
        else:
            show_sidemenu = self.show_sidemenu

        show_before_tax: bool | None | Unset
        if isinstance(self.show_before_tax, Unset):
            show_before_tax = UNSET
        else:
            show_before_tax = self.show_before_tax

        pipelines_preference_list: bool | None | Unset
        if isinstance(self.pipelines_preference_list, Unset):
            pipelines_preference_list = UNSET
        else:
            pipelines_preference_list = self.pipelines_preference_list

        orgusers_preference_list: bool | None | Unset
        if isinstance(self.orgusers_preference_list, Unset):
            orgusers_preference_list = UNSET
        else:
            orgusers_preference_list = self.orgusers_preference_list

        posts_preference_list: bool | None | Unset
        if isinstance(self.posts_preference_list, Unset):
            posts_preference_list = UNSET
        else:
            posts_preference_list = self.posts_preference_list

        tasks_preference_list: bool | None | Unset
        if isinstance(self.tasks_preference_list, Unset):
            tasks_preference_list = UNSET
        else:
            tasks_preference_list = self.tasks_preference_list

        phase_months_preference_table: bool | None | Unset
        if isinstance(self.phase_months_preference_table, Unset):
            phase_months_preference_table = UNSET
        else:
            phase_months_preference_table = self.phase_months_preference_table

        two_factors_auth_activated: bool | None | Unset
        if isinstance(self.two_factors_auth_activated, Unset):
            two_factors_auth_activated = UNSET
        else:
            two_factors_auth_activated = self.two_factors_auth_activated

        two_factors_auth_verified: bool | None | Unset
        if isinstance(self.two_factors_auth_verified, Unset):
            two_factors_auth_verified = UNSET
        else:
            two_factors_auth_verified = self.two_factors_auth_verified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if selected_org is not UNSET:
            field_dict["selected_org"] = selected_org
        if selected_team is not UNSET:
            field_dict["selected_team"] = selected_team
        if signup_completed is not UNSET:
            field_dict["signup_completed"] = signup_completed
        if locale is not UNSET:
            field_dict["locale"] = locale
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if is_beta is not UNSET:
            field_dict["is_beta"] = is_beta
        if show_financials is not UNSET:
            field_dict["show_financials"] = show_financials
        if show_invoicing is not UNSET:
            field_dict["show_invoicing"] = show_invoicing
        if show_timeline is not UNSET:
            field_dict["show_timeline"] = show_timeline
        if show_sidemenu is not UNSET:
            field_dict["show_sidemenu"] = show_sidemenu
        if show_before_tax is not UNSET:
            field_dict["show_before_tax"] = show_before_tax
        if pipelines_preference_list is not UNSET:
            field_dict["pipelines_preference_list"] = pipelines_preference_list
        if orgusers_preference_list is not UNSET:
            field_dict["orgusers_preference_list"] = orgusers_preference_list
        if posts_preference_list is not UNSET:
            field_dict["posts_preference_list"] = posts_preference_list
        if tasks_preference_list is not UNSET:
            field_dict["tasks_preference_list"] = tasks_preference_list
        if phase_months_preference_table is not UNSET:
            field_dict["phase_months_preference_table"] = phase_months_preference_table
        if two_factors_auth_activated is not UNSET:
            field_dict["two_factors_auth_activated"] = two_factors_auth_activated
        if two_factors_auth_verified is not UNSET:
            field_dict["two_factors_auth_verified"] = two_factors_auth_verified

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_selected_org(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        selected_org = _parse_selected_org(d.pop("selected_org", UNSET))

        def _parse_selected_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        selected_team = _parse_selected_team(d.pop("selected_team", UNSET))

        def _parse_signup_completed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        signup_completed = _parse_signup_completed(d.pop("signup_completed", UNSET))

        _locale = d.pop("locale", UNSET)
        locale: PatchedProfileInputRequestLocale | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = PatchedProfileInputRequestLocale(_locale)

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

        def _parse_is_beta(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_beta = _parse_is_beta(d.pop("is_beta", UNSET))

        def _parse_show_financials(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_financials = _parse_show_financials(d.pop("show_financials", UNSET))

        def _parse_show_invoicing(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_invoicing = _parse_show_invoicing(d.pop("show_invoicing", UNSET))

        def _parse_show_timeline(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_timeline = _parse_show_timeline(d.pop("show_timeline", UNSET))

        def _parse_show_sidemenu(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_sidemenu = _parse_show_sidemenu(d.pop("show_sidemenu", UNSET))

        def _parse_show_before_tax(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_before_tax = _parse_show_before_tax(d.pop("show_before_tax", UNSET))

        def _parse_pipelines_preference_list(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        pipelines_preference_list = _parse_pipelines_preference_list(
            d.pop("pipelines_preference_list", UNSET)
        )

        def _parse_orgusers_preference_list(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        orgusers_preference_list = _parse_orgusers_preference_list(
            d.pop("orgusers_preference_list", UNSET)
        )

        def _parse_posts_preference_list(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        posts_preference_list = _parse_posts_preference_list(d.pop("posts_preference_list", UNSET))

        def _parse_tasks_preference_list(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        tasks_preference_list = _parse_tasks_preference_list(d.pop("tasks_preference_list", UNSET))

        def _parse_phase_months_preference_table(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        phase_months_preference_table = _parse_phase_months_preference_table(
            d.pop("phase_months_preference_table", UNSET)
        )

        def _parse_two_factors_auth_activated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        two_factors_auth_activated = _parse_two_factors_auth_activated(
            d.pop("two_factors_auth_activated", UNSET)
        )

        def _parse_two_factors_auth_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        two_factors_auth_verified = _parse_two_factors_auth_verified(
            d.pop("two_factors_auth_verified", UNSET)
        )

        patched_profile_input_request = cls(
            selected_org=selected_org,
            selected_team=selected_team,
            signup_completed=signup_completed,
            locale=locale,
            timezone=timezone,
            is_beta=is_beta,
            show_financials=show_financials,
            show_invoicing=show_invoicing,
            show_timeline=show_timeline,
            show_sidemenu=show_sidemenu,
            show_before_tax=show_before_tax,
            pipelines_preference_list=pipelines_preference_list,
            orgusers_preference_list=orgusers_preference_list,
            posts_preference_list=posts_preference_list,
            tasks_preference_list=tasks_preference_list,
            phase_months_preference_table=phase_months_preference_table,
            two_factors_auth_activated=two_factors_auth_activated,
            two_factors_auth_verified=two_factors_auth_verified,
        )

        patched_profile_input_request.additional_properties = d
        return patched_profile_input_request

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
