from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Invitation")


@_attrs_define
class Invitation:
    """
    Attributes:
        org (int | None | Unset):
        team (int | None | Unset):
        invitor (int | None | Unset):
        invitee (int | None | Unset):
        email (None | str | Unset):
        is_accepted (bool | None | Unset):
        accepted_at (None | str | Unset):
        absolute_accept_url (None | str | Unset):
        api_url (None | str | Unset):
        code (None | Unset | UUID):
        pk (int | None | Unset):
        invitor_display (None | str | Unset):
        invitee_display (None | str | Unset):
    """

    org: int | None | Unset = UNSET
    team: int | None | Unset = UNSET
    invitor: int | None | Unset = UNSET
    invitee: int | None | Unset = UNSET
    email: None | str | Unset = UNSET
    is_accepted: bool | None | Unset = UNSET
    accepted_at: None | str | Unset = UNSET
    absolute_accept_url: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    code: None | Unset | UUID = UNSET
    pk: int | None | Unset = UNSET
    invitor_display: None | str | Unset = UNSET
    invitee_display: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        org: int | None | Unset
        if isinstance(self.org, Unset):
            org = UNSET
        else:
            org = self.org

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        invitor: int | None | Unset
        if isinstance(self.invitor, Unset):
            invitor = UNSET
        else:
            invitor = self.invitor

        invitee: int | None | Unset
        if isinstance(self.invitee, Unset):
            invitee = UNSET
        else:
            invitee = self.invitee

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        is_accepted: bool | None | Unset
        if isinstance(self.is_accepted, Unset):
            is_accepted = UNSET
        else:
            is_accepted = self.is_accepted

        accepted_at: None | str | Unset
        if isinstance(self.accepted_at, Unset):
            accepted_at = UNSET
        else:
            accepted_at = self.accepted_at

        absolute_accept_url: None | str | Unset
        if isinstance(self.absolute_accept_url, Unset):
            absolute_accept_url = UNSET
        else:
            absolute_accept_url = self.absolute_accept_url

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        elif isinstance(self.code, UUID):
            code = str(self.code)
        else:
            code = self.code

        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        invitor_display: None | str | Unset
        if isinstance(self.invitor_display, Unset):
            invitor_display = UNSET
        else:
            invitor_display = self.invitor_display

        invitee_display: None | str | Unset
        if isinstance(self.invitee_display, Unset):
            invitee_display = UNSET
        else:
            invitee_display = self.invitee_display

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if org is not UNSET:
            field_dict["org"] = org
        if team is not UNSET:
            field_dict["team"] = team
        if invitor is not UNSET:
            field_dict["invitor"] = invitor
        if invitee is not UNSET:
            field_dict["invitee"] = invitee
        if email is not UNSET:
            field_dict["email"] = email
        if is_accepted is not UNSET:
            field_dict["is_accepted"] = is_accepted
        if accepted_at is not UNSET:
            field_dict["accepted_at"] = accepted_at
        if absolute_accept_url is not UNSET:
            field_dict["absolute_accept_url"] = absolute_accept_url
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if code is not UNSET:
            field_dict["code"] = code
        if pk is not UNSET:
            field_dict["pk"] = pk
        if invitor_display is not UNSET:
            field_dict["invitor_display"] = invitor_display
        if invitee_display is not UNSET:
            field_dict["invitee_display"] = invitee_display

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_org(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        org = _parse_org(d.pop("org", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_invitor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invitor = _parse_invitor(d.pop("invitor", UNSET))

        def _parse_invitee(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invitee = _parse_invitee(d.pop("invitee", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_is_accepted(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_accepted = _parse_is_accepted(d.pop("is_accepted", UNSET))

        def _parse_accepted_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accepted_at = _parse_accepted_at(d.pop("accepted_at", UNSET))

        def _parse_absolute_accept_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_accept_url = _parse_absolute_accept_url(d.pop("absolute_accept_url", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_code(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                code_type_0 = UUID(data)

                return code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        code = _parse_code(d.pop("code", UNSET))

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_invitor_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invitor_display = _parse_invitor_display(d.pop("invitor_display", UNSET))

        def _parse_invitee_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invitee_display = _parse_invitee_display(d.pop("invitee_display", UNSET))

        invitation = cls(
            org=org,
            team=team,
            invitor=invitor,
            invitee=invitee,
            email=email,
            is_accepted=is_accepted,
            accepted_at=accepted_at,
            absolute_accept_url=absolute_accept_url,
            api_url=api_url,
            code=code,
            pk=pk,
            invitor_display=invitor_display,
            invitee_display=invitee_display,
        )

        invitation.additional_properties = d
        return invitation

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
