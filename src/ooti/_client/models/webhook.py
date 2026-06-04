from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.webhook_integration_type import WebhookIntegrationType
from ..types import UNSET, Unset

T = TypeVar("T", bound="Webhook")


@_attrs_define
class Webhook:
    """Serializer for webhooks

    Attributes:
        id (int | None | Unset):
        name (None | str | Unset):
        description (None | str | Unset): Optional description of what this webhook does
        integration_type (WebhookIntegrationType | Unset): * `zapier` - Zapier
            * `make` - Make (Integromat)
            * `n8n` - n8n
            * `custom` - Custom Integration
        trigger_types (Any | Unset): List of events that trigger this webhook
        trigger_type (None | str | Unset):
        trigger_name (None | str | Unset):
        target_url (None | str | Unset):
        event_id_field (None | str | Unset): Field to use for deduplication (usually 'id')
        is_active (bool | None | Unset):
        created_at (datetime.datetime | None | Unset):
        last_triggered (datetime.datetime | None | Unset):
        trigger_count (int | None | Unset): Number of times this webhook has been triggered
    """

    id: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    integration_type: WebhookIntegrationType | Unset = UNSET
    trigger_types: Any | Unset = UNSET
    trigger_type: None | str | Unset = UNSET
    trigger_name: None | str | Unset = UNSET
    target_url: None | str | Unset = UNSET
    event_id_field: None | str | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    last_triggered: datetime.datetime | None | Unset = UNSET
    trigger_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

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

        trigger_name: None | str | Unset
        if isinstance(self.trigger_name, Unset):
            trigger_name = UNSET
        else:
            trigger_name = self.trigger_name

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

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        last_triggered: None | str | Unset
        if isinstance(self.last_triggered, Unset):
            last_triggered = UNSET
        elif isinstance(self.last_triggered, datetime.datetime):
            last_triggered = self.last_triggered.isoformat()
        else:
            last_triggered = self.last_triggered

        trigger_count: int | None | Unset
        if isinstance(self.trigger_count, Unset):
            trigger_count = UNSET
        else:
            trigger_count = self.trigger_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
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
        if trigger_name is not UNSET:
            field_dict["trigger_name"] = trigger_name
        if target_url is not UNSET:
            field_dict["target_url"] = target_url
        if event_id_field is not UNSET:
            field_dict["event_id_field"] = event_id_field
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if last_triggered is not UNSET:
            field_dict["last_triggered"] = last_triggered
        if trigger_count is not UNSET:
            field_dict["trigger_count"] = trigger_count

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
        integration_type: WebhookIntegrationType | Unset
        if isinstance(_integration_type, Unset):
            integration_type = UNSET
        else:
            integration_type = WebhookIntegrationType(_integration_type)

        trigger_types = d.pop("trigger_types", UNSET)

        def _parse_trigger_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger_type = _parse_trigger_type(d.pop("trigger_type", UNSET))

        def _parse_trigger_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trigger_name = _parse_trigger_name(d.pop("trigger_name", UNSET))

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

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_last_triggered(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_triggered_type_0 = datetime.datetime.fromisoformat(data)

                return last_triggered_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_triggered = _parse_last_triggered(d.pop("last_triggered", UNSET))

        def _parse_trigger_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trigger_count = _parse_trigger_count(d.pop("trigger_count", UNSET))

        webhook = cls(
            id=id,
            name=name,
            description=description,
            integration_type=integration_type,
            trigger_types=trigger_types,
            trigger_type=trigger_type,
            trigger_name=trigger_name,
            target_url=target_url,
            event_id_field=event_id_field,
            is_active=is_active,
            created_at=created_at,
            last_triggered=last_triggered,
            trigger_count=trigger_count,
        )

        webhook.additional_properties = d
        return webhook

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
