from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.webhook_create_request_integration_type import WebhookCreateRequestIntegrationType
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookCreateRequest")


@_attrs_define
class WebhookCreateRequest:
    """Serializer for creating webhooks

    Attributes:
        name (None | str | Unset):
        description (None | str | Unset): Optional description of what this webhook does
        integration_type (WebhookCreateRequestIntegrationType | Unset): * `zapier` - Zapier
            * `make` - Make (Integromat)
            * `n8n` - n8n
            * `custom` - Custom Integration
        trigger_types (Any | Unset): List of events that trigger this webhook
        trigger_type (None | str | Unset):
        target_url (None | str | Unset):
        event_id_field (None | str | Unset): Field to use for deduplication (usually 'id')
        generate_secret (bool | None | Unset): Whether to generate a secret key for this webhook Default: False.
        is_active (bool | None | Unset):
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    integration_type: WebhookCreateRequestIntegrationType | Unset = UNSET
    trigger_types: Any | Unset = UNSET
    trigger_type: None | str | Unset = UNSET
    target_url: None | str | Unset = UNSET
    event_id_field: None | str | Unset = UNSET
    generate_secret: bool | None | Unset = False
    is_active: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        integration_type: str | Unset = UNSET
        if not isinstance(self.integration_type, Unset):
            integration_type = self.integration_type.value

        trigger_types = self.trigger_types

        trigger_type: None | str | Unset
        if isinstance(self.trigger_type, Unset):
            trigger_type = UNSET
        else:
            trigger_type = self.trigger_type

        target_url: None | str | Unset
        if isinstance(self.target_url, Unset):
            target_url = UNSET
        else:
            target_url = self.target_url

        event_id_field: None | str | Unset
        if isinstance(self.event_id_field, Unset):
            event_id_field = UNSET
        else:
            event_id_field = self.event_id_field

        generate_secret: bool | None | Unset
        if isinstance(self.generate_secret, Unset):
            generate_secret = UNSET
        else:
            generate_secret = self.generate_secret

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if integration_type is not UNSET:
            field_dict["integration_type"] = integration_type
        if trigger_types is not UNSET:
            field_dict["trigger_types"] = trigger_types
        if trigger_type is not UNSET:
            field_dict["trigger_type"] = trigger_type
        if target_url is not UNSET:
            field_dict["target_url"] = target_url
        if event_id_field is not UNSET:
            field_dict["event_id_field"] = event_id_field
        if generate_secret is not UNSET:
            field_dict["generate_secret"] = generate_secret
        if is_active is not UNSET:
            field_dict["is_active"] = is_active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _integration_type = d.pop("integration_type", UNSET)
        integration_type: WebhookCreateRequestIntegrationType | Unset
        if isinstance(_integration_type, Unset):
            integration_type = UNSET
        else:
            integration_type = WebhookCreateRequestIntegrationType(_integration_type)

        trigger_types = d.pop("trigger_types", UNSET)

        def _parse_trigger_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger_type = _parse_trigger_type(d.pop("trigger_type", UNSET))

        def _parse_target_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_url = _parse_target_url(d.pop("target_url", UNSET))

        def _parse_event_id_field(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        event_id_field = _parse_event_id_field(d.pop("event_id_field", UNSET))

        def _parse_generate_secret(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        generate_secret = _parse_generate_secret(d.pop("generate_secret", UNSET))

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        webhook_create_request = cls(
            name=name,
            description=description,
            integration_type=integration_type,
            trigger_types=trigger_types,
            trigger_type=trigger_type,
            target_url=target_url,
            event_id_field=event_id_field,
            generate_secret=generate_secret,
            is_active=is_active,
        )

        webhook_create_request.additional_properties = d
        return webhook_create_request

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
