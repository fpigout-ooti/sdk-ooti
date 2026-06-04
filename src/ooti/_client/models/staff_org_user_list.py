from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StaffOrgUserList")


@_attrs_define
class StaffOrgUserList:
    """
    Attributes:
        pk (int | None | Unset):
        org_id (int | None | Unset):
        user_id (int | None | Unset):
        is_present (bool | None | Unset):
        is_client (bool | None | Unset):
        is_invited (None | str | Unset):
        has_access (bool | None | Unset):
        is_archived (bool | None | Unset):
        is_admin (None | str | Unset):
        is_org_owner (None | str | Unset):
        can_log_expenses (bool | None | Unset):
        can_log_expenses_on_all_projects (bool | None | Unset):
        can_manage_contacts (bool | None | Unset):
        can_access_inbound_emails (bool | None | Unset):
        can_access_outbound_emails (bool | None | Unset):
        can_access_blog (bool | None | Unset):
        can_access_tasks (bool | None | Unset):
        can_access_shared_notes (bool | None | Unset):
        manually_enter_hours (bool | None | Unset):
        enters_hours (bool | None | Unset):
        trips_enabled (bool | None | Unset):
        email (None | str | Unset):
        first_name (None | str | Unset):
        last_name (None | str | Unset):
        date_joined (None | str | Unset):
    """

    pk: int | None | Unset = UNSET
    org_id: int | None | Unset = UNSET
    user_id: int | None | Unset = UNSET
    is_present: bool | None | Unset = UNSET
    is_client: bool | None | Unset = UNSET
    is_invited: None | str | Unset = UNSET
    has_access: bool | None | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    is_admin: None | str | Unset = UNSET
    is_org_owner: None | str | Unset = UNSET
    can_log_expenses: bool | None | Unset = UNSET
    can_log_expenses_on_all_projects: bool | None | Unset = UNSET
    can_manage_contacts: bool | None | Unset = UNSET
    can_access_inbound_emails: bool | None | Unset = UNSET
    can_access_outbound_emails: bool | None | Unset = UNSET
    can_access_blog: bool | None | Unset = UNSET
    can_access_tasks: bool | None | Unset = UNSET
    can_access_shared_notes: bool | None | Unset = UNSET
    manually_enter_hours: bool | None | Unset = UNSET
    enters_hours: bool | None | Unset = UNSET
    trips_enabled: bool | None | Unset = UNSET
    email: None | str | Unset = UNSET
    first_name: None | str | Unset = UNSET
    last_name: None | str | Unset = UNSET
    date_joined: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        org_id: int | None | Unset
        if isinstance(self.org_id, Unset):
            org_id = UNSET
        else:
            org_id = self.org_id

        user_id: int | None | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        is_present: bool | None | Unset
        if isinstance(self.is_present, Unset):
            is_present = UNSET
        else:
            is_present = self.is_present

        is_client: bool | None | Unset
        if isinstance(self.is_client, Unset):
            is_client = UNSET
        else:
            is_client = self.is_client

        is_invited: None | str | Unset
        if isinstance(self.is_invited, Unset):
            is_invited = UNSET
        else:
            is_invited = self.is_invited

        has_access: bool | None | Unset
        if isinstance(self.has_access, Unset):
            has_access = UNSET
        else:
            has_access = self.has_access

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        is_admin: None | str | Unset
        if isinstance(self.is_admin, Unset):
            is_admin = UNSET
        else:
            is_admin = self.is_admin

        is_org_owner: None | str | Unset
        if isinstance(self.is_org_owner, Unset):
            is_org_owner = UNSET
        else:
            is_org_owner = self.is_org_owner

        can_log_expenses: bool | None | Unset
        if isinstance(self.can_log_expenses, Unset):
            can_log_expenses = UNSET
        else:
            can_log_expenses = self.can_log_expenses

        can_log_expenses_on_all_projects: bool | None | Unset
        if isinstance(self.can_log_expenses_on_all_projects, Unset):
            can_log_expenses_on_all_projects = UNSET
        else:
            can_log_expenses_on_all_projects = self.can_log_expenses_on_all_projects

        can_manage_contacts: bool | None | Unset
        if isinstance(self.can_manage_contacts, Unset):
            can_manage_contacts = UNSET
        else:
            can_manage_contacts = self.can_manage_contacts

        can_access_inbound_emails: bool | None | Unset
        if isinstance(self.can_access_inbound_emails, Unset):
            can_access_inbound_emails = UNSET
        else:
            can_access_inbound_emails = self.can_access_inbound_emails

        can_access_outbound_emails: bool | None | Unset
        if isinstance(self.can_access_outbound_emails, Unset):
            can_access_outbound_emails = UNSET
        else:
            can_access_outbound_emails = self.can_access_outbound_emails

        can_access_blog: bool | None | Unset
        if isinstance(self.can_access_blog, Unset):
            can_access_blog = UNSET
        else:
            can_access_blog = self.can_access_blog

        can_access_tasks: bool | None | Unset
        if isinstance(self.can_access_tasks, Unset):
            can_access_tasks = UNSET
        else:
            can_access_tasks = self.can_access_tasks

        can_access_shared_notes: bool | None | Unset
        if isinstance(self.can_access_shared_notes, Unset):
            can_access_shared_notes = UNSET
        else:
            can_access_shared_notes = self.can_access_shared_notes

        manually_enter_hours: bool | None | Unset
        if isinstance(self.manually_enter_hours, Unset):
            manually_enter_hours = UNSET
        else:
            manually_enter_hours = self.manually_enter_hours

        enters_hours: bool | None | Unset
        if isinstance(self.enters_hours, Unset):
            enters_hours = UNSET
        else:
            enters_hours = self.enters_hours

        trips_enabled: bool | None | Unset
        if isinstance(self.trips_enabled, Unset):
            trips_enabled = UNSET
        else:
            trips_enabled = self.trips_enabled

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

        date_joined: None | str | Unset
        if isinstance(self.date_joined, Unset):
            date_joined = UNSET
        else:
            date_joined = self.date_joined

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pk is not UNSET:
            field_dict["pk"] = pk
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if is_present is not UNSET:
            field_dict["is_present"] = is_present
        if is_client is not UNSET:
            field_dict["is_client"] = is_client
        if is_invited is not UNSET:
            field_dict["is_invited"] = is_invited
        if has_access is not UNSET:
            field_dict["has_access"] = has_access
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if is_admin is not UNSET:
            field_dict["is_admin"] = is_admin
        if is_org_owner is not UNSET:
            field_dict["is_org_owner"] = is_org_owner
        if can_log_expenses is not UNSET:
            field_dict["can_log_expenses"] = can_log_expenses
        if can_log_expenses_on_all_projects is not UNSET:
            field_dict["can_log_expenses_on_all_projects"] = can_log_expenses_on_all_projects
        if can_manage_contacts is not UNSET:
            field_dict["can_manage_contacts"] = can_manage_contacts
        if can_access_inbound_emails is not UNSET:
            field_dict["can_access_inbound_emails"] = can_access_inbound_emails
        if can_access_outbound_emails is not UNSET:
            field_dict["can_access_outbound_emails"] = can_access_outbound_emails
        if can_access_blog is not UNSET:
            field_dict["can_access_blog"] = can_access_blog
        if can_access_tasks is not UNSET:
            field_dict["can_access_tasks"] = can_access_tasks
        if can_access_shared_notes is not UNSET:
            field_dict["can_access_shared_notes"] = can_access_shared_notes
        if manually_enter_hours is not UNSET:
            field_dict["manually_enter_hours"] = manually_enter_hours
        if enters_hours is not UNSET:
            field_dict["enters_hours"] = enters_hours
        if trips_enabled is not UNSET:
            field_dict["trips_enabled"] = trips_enabled
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if date_joined is not UNSET:
            field_dict["date_joined"] = date_joined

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

        def _parse_org_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        org_id = _parse_org_id(d.pop("org_id", UNSET))

        def _parse_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        def _parse_is_present(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_present = _parse_is_present(d.pop("is_present", UNSET))

        def _parse_is_client(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_client = _parse_is_client(d.pop("is_client", UNSET))

        def _parse_is_invited(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_invited = _parse_is_invited(d.pop("is_invited", UNSET))

        def _parse_has_access(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_access = _parse_has_access(d.pop("has_access", UNSET))

        def _parse_is_archived(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_archived = _parse_is_archived(d.pop("is_archived", UNSET))

        def _parse_is_admin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_admin = _parse_is_admin(d.pop("is_admin", UNSET))

        def _parse_is_org_owner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_org_owner = _parse_is_org_owner(d.pop("is_org_owner", UNSET))

        def _parse_can_log_expenses(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_log_expenses = _parse_can_log_expenses(d.pop("can_log_expenses", UNSET))

        def _parse_can_log_expenses_on_all_projects(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_log_expenses_on_all_projects = _parse_can_log_expenses_on_all_projects(
            d.pop("can_log_expenses_on_all_projects", UNSET)
        )

        def _parse_can_manage_contacts(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_manage_contacts = _parse_can_manage_contacts(d.pop("can_manage_contacts", UNSET))

        def _parse_can_access_inbound_emails(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_access_inbound_emails = _parse_can_access_inbound_emails(
            d.pop("can_access_inbound_emails", UNSET)
        )

        def _parse_can_access_outbound_emails(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_access_outbound_emails = _parse_can_access_outbound_emails(
            d.pop("can_access_outbound_emails", UNSET)
        )

        def _parse_can_access_blog(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_access_blog = _parse_can_access_blog(d.pop("can_access_blog", UNSET))

        def _parse_can_access_tasks(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_access_tasks = _parse_can_access_tasks(d.pop("can_access_tasks", UNSET))

        def _parse_can_access_shared_notes(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_access_shared_notes = _parse_can_access_shared_notes(
            d.pop("can_access_shared_notes", UNSET)
        )

        def _parse_manually_enter_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        manually_enter_hours = _parse_manually_enter_hours(d.pop("manually_enter_hours", UNSET))

        def _parse_enters_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enters_hours = _parse_enters_hours(d.pop("enters_hours", UNSET))

        def _parse_trips_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        trips_enabled = _parse_trips_enabled(d.pop("trips_enabled", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("first_name", UNSET))

        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("last_name", UNSET))

        def _parse_date_joined(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_joined = _parse_date_joined(d.pop("date_joined", UNSET))

        staff_org_user_list = cls(
            pk=pk,
            org_id=org_id,
            user_id=user_id,
            is_present=is_present,
            is_client=is_client,
            is_invited=is_invited,
            has_access=has_access,
            is_archived=is_archived,
            is_admin=is_admin,
            is_org_owner=is_org_owner,
            can_log_expenses=can_log_expenses,
            can_log_expenses_on_all_projects=can_log_expenses_on_all_projects,
            can_manage_contacts=can_manage_contacts,
            can_access_inbound_emails=can_access_inbound_emails,
            can_access_outbound_emails=can_access_outbound_emails,
            can_access_blog=can_access_blog,
            can_access_tasks=can_access_tasks,
            can_access_shared_notes=can_access_shared_notes,
            manually_enter_hours=manually_enter_hours,
            enters_hours=enters_hours,
            trips_enabled=trips_enabled,
            email=email,
            first_name=first_name,
            last_name=last_name,
            date_joined=date_joined,
        )

        staff_org_user_list.additional_properties = d
        return staff_org_user_list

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
