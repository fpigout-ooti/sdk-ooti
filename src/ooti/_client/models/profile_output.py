from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.profile_output_locale import ProfileOutputLocale
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProfileOutput")


@_attrs_define
class ProfileOutput:
    """
    Attributes:
        pk (int | None | Unset):
        api_url (None | str | Unset):
        user (int | None | Unset):
        selected_org (int | None | Unset):
        selected_team (int | None | Unset):
        is_beta (bool | None | Unset):
        show_financials (bool | None | Unset):
        show_invoicing (bool | None | Unset):
        show_timeline (bool | None | Unset):
        show_sidemenu (bool | None | Unset):
        signup_completed (bool | None | Unset):
        locale (ProfileOutputLocale | Unset): * `fr` - Français
            * `en` - Anglais
            * `it` - Italien
            * `es` - Espagnol
            * `pt` - Portugais
            * `nl` - Hollandais
            * `de` - Allemand
            * `pt-BR` - Portuguese (Brazil)
        timezone (None | str | Unset):
        show_before_tax (bool | None | Unset):
        pipelines_preference_list (bool | None | Unset):
        orgusers_preference_list (bool | None | Unset):
        posts_preference_list (bool | None | Unset):
        tasks_preference_list (bool | None | Unset):
        phase_months_preference_table (bool | None | Unset):
        has_verified_email (None | str | Unset):
        two_factors_auth_activated (bool | None | Unset):
        two_factors_auth_verified (bool | None | Unset):
        domain_exists (None | str | Unset):
        is_staff (None | str | Unset):
    """

    pk: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    user: int | None | Unset = UNSET
    selected_org: int | None | Unset = UNSET
    selected_team: int | None | Unset = UNSET
    is_beta: bool | None | Unset = UNSET
    show_financials: bool | None | Unset = UNSET
    show_invoicing: bool | None | Unset = UNSET
    show_timeline: bool | None | Unset = UNSET
    show_sidemenu: bool | None | Unset = UNSET
    signup_completed: bool | None | Unset = UNSET
    locale: ProfileOutputLocale | Unset = UNSET
    timezone: None | str | Unset = UNSET
    show_before_tax: bool | None | Unset = UNSET
    pipelines_preference_list: bool | None | Unset = UNSET
    orgusers_preference_list: bool | None | Unset = UNSET
    posts_preference_list: bool | None | Unset = UNSET
    tasks_preference_list: bool | None | Unset = UNSET
    phase_months_preference_table: bool | None | Unset = UNSET
    has_verified_email: None | str | Unset = UNSET
    two_factors_auth_activated: bool | None | Unset = UNSET
    two_factors_auth_verified: bool | None | Unset = UNSET
    domain_exists: None | str | Unset = UNSET
    is_staff: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        user: int | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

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

        has_verified_email: None | str | Unset
        if isinstance(self.has_verified_email, Unset):
            has_verified_email = UNSET
        else:
            has_verified_email = self.has_verified_email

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

        domain_exists: None | str | Unset
        if isinstance(self.domain_exists, Unset):
            domain_exists = UNSET
        else:
            domain_exists = self.domain_exists

        is_staff: None | str | Unset
        if isinstance(self.is_staff, Unset):
            is_staff = UNSET
        else:
            is_staff = self.is_staff

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pk is not UNSET:
            field_dict["pk"] = pk
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if user is not UNSET:
            field_dict["user"] = user
        if selected_org is not UNSET:
            field_dict["selected_org"] = selected_org
        if selected_team is not UNSET:
            field_dict["selected_team"] = selected_team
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
        if signup_completed is not UNSET:
            field_dict["signup_completed"] = signup_completed
        if locale is not UNSET:
            field_dict["locale"] = locale
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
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
        if has_verified_email is not UNSET:
            field_dict["has_verified_email"] = has_verified_email
        if two_factors_auth_activated is not UNSET:
            field_dict["two_factors_auth_activated"] = two_factors_auth_activated
        if two_factors_auth_verified is not UNSET:
            field_dict["two_factors_auth_verified"] = two_factors_auth_verified
        if domain_exists is not UNSET:
            field_dict["domain_exists"] = domain_exists
        if is_staff is not UNSET:
            field_dict["is_staff"] = is_staff

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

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

        def _parse_signup_completed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        signup_completed = _parse_signup_completed(d.pop("signup_completed", UNSET))

        _locale = d.pop("locale", UNSET)
        locale: ProfileOutputLocale | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = ProfileOutputLocale(_locale)

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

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

        def _parse_has_verified_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        has_verified_email = _parse_has_verified_email(d.pop("has_verified_email", UNSET))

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

        def _parse_domain_exists(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain_exists = _parse_domain_exists(d.pop("domain_exists", UNSET))

        def _parse_is_staff(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_staff = _parse_is_staff(d.pop("is_staff", UNSET))

        profile_output = cls(
            pk=pk,
            api_url=api_url,
            user=user,
            selected_org=selected_org,
            selected_team=selected_team,
            is_beta=is_beta,
            show_financials=show_financials,
            show_invoicing=show_invoicing,
            show_timeline=show_timeline,
            show_sidemenu=show_sidemenu,
            signup_completed=signup_completed,
            locale=locale,
            timezone=timezone,
            show_before_tax=show_before_tax,
            pipelines_preference_list=pipelines_preference_list,
            orgusers_preference_list=orgusers_preference_list,
            posts_preference_list=posts_preference_list,
            tasks_preference_list=tasks_preference_list,
            phase_months_preference_table=phase_months_preference_table,
            has_verified_email=has_verified_email,
            two_factors_auth_activated=two_factors_auth_activated,
            two_factors_auth_verified=two_factors_auth_verified,
            domain_exists=domain_exists,
            is_staff=is_staff,
        )

        profile_output.additional_properties = d
        return profile_output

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
