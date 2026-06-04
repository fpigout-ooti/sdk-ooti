from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationsWebhookSubscribeCreateBody")


@_attrs_define
class IntegrationsWebhookSubscribeCreateBody:
    """
    Attributes:
        trigger_type (str | Unset):
        hook_url (str | Unset):
        platform (str | Unset):
    """

    trigger_type: str | Unset = UNSET
    hook_url: str | Unset = UNSET
    platform: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        trigger_type = self.trigger_type

        hook_url = self.hook_url

        platform = self.platform

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if trigger_type is not UNSET:
            field_dict["trigger_type"] = trigger_type
        if hook_url is not UNSET:
            field_dict["hookUrl"] = hook_url
        if platform is not UNSET:
            field_dict["platform"] = platform

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trigger_type = d.pop("trigger_type", UNSET)

        hook_url = d.pop("hookUrl", UNSET)

        platform = d.pop("platform", UNSET)

        integrations_webhook_subscribe_create_body = cls(
            trigger_type=trigger_type,
            hook_url=hook_url,
            platform=platform,
        )

        integrations_webhook_subscribe_create_body.additional_properties = d
        return integrations_webhook_subscribe_create_body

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
