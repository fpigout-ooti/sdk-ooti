from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InvitationRequest")


@_attrs_define
class InvitationRequest:
    """
    Attributes:
        team (int | None | Unset):
        invitor (int | None | Unset):
        invitee (int | None | Unset):
        email (None | str | Unset):
        is_accepted (bool | None | Unset):
    """

    team: int | None | Unset = UNSET
    invitor: int | None | Unset = UNSET
    invitee: int | None | Unset = UNSET
    email: None | str | Unset = UNSET
    is_accepted: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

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

        invitation_request = cls(
            team=team,
            invitor=invitor,
            invitee=invitee,
            email=email,
            is_accepted=is_accepted,
        )

        invitation_request.additional_properties = d
        return invitation_request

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
