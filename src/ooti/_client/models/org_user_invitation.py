from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.org_user_invitation_emp_type_type_1 import OrgUserInvitationEmpTypeType1
from ..models.org_user_invitation_emp_type_type_2_type_1 import OrgUserInvitationEmpTypeType2Type1
from ..models.org_user_invitation_emp_type_type_3_type_1 import OrgUserInvitationEmpTypeType3Type1
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invitation import Invitation


T = TypeVar("T", bound="OrgUserInvitation")


@_attrs_define
class OrgUserInvitation:
    """
    Attributes:
        pk (int | None | Unset):
        display (None | str | Unset): Display name for UI purposes.
        display_name (None | str | Unset):
        absolute_url (None | str | Unset):
        api_url (None | str | Unset):
        department (int | None | Unset):
        emp_type (None | OrgUserInvitationEmpTypeType1 | OrgUserInvitationEmpTypeType2Type1 |
            OrgUserInvitationEmpTypeType3Type1 | Unset): * `employee` - Collaborateur
            * `consultant` - Consultant
            * `intern` - Stagiaire
            * `freelancer` - Prestataire
            * `student` - Étudient
        emp_type_display (None | str | Unset):
        birthday (datetime.date | None | Unset):
        can_access_blog (bool | None | Unset):
        can_access_inbound_emails (bool | None | Unset):
        can_access_outbound_emails (bool | None | Unset):
        can_access_shared_notes (bool | None | Unset):
        can_access_tasks (bool | None | Unset):
        can_enter_timeoff_for_anybody (bool | None | Unset):
        can_log_expenses (bool | None | Unset):
        can_log_expenses_on_all_projects (bool | None | Unset):
        can_log_hours_for_anybody (bool | None | Unset):
        can_manage_contacts (bool | None | Unset):
        can_modify_validated_hours (bool | None | Unset):
        contractors (list[int | None] | None | Unset):
        copy_last_week_timelogs_with_data (bool | None | Unset):
        daily_hours_limit (float | None | Unset):
        days_per_week (int | None | Unset):
        deductible_meals (float | None | Unset):
        email (None | str | Unset):
        enable_timeoff_balance_management (bool | None | Unset):
        enable_validation_management (bool | None | Unset):
        end_date (datetime.date | None | Unset):
        enters_hours (bool | None | Unset):
        enters_timeoff (bool | None | Unset):
        expenses_validatees (list[int | None] | None | Unset):
        expenses_validators (list[int | None] | None | Unset):
        first_name (None | str | Unset):
        has_access (bool | None | Unset):
        has_overtime_premium (bool | None | Unset):
        invitation (Invitation | None | Unset):
        is_active (None | str | Unset):
        is_admin (None | str | Unset):
        is_archived (bool | None | Unset):
        is_client (bool | None | Unset):
        is_guest (bool | None | Unset):
        is_present (bool | None | Unset):
        last_login (None | str | Unset):
        last_name (None | str | Unset):
        manually_enter_hours (bool | None | Unset):
        mobile (None | str | Unset):
        non_project_work_pct (float | None | Unset):
        on_payroll (bool | None | Unset):
        overtime_enabled (bool | None | Unset):
        pay_per_hour (float | None | Unset):
        pay_per_month (float | None | Unset):
        payable_per_hour (float | None | Unset):
        payroll_observations (None | str | Unset):
        payroll_team (int | None | Unset):
        payroll_team_display (None | str | Unset):
        permissionsset (int | None | Unset):
        permissionsset_display (None | str | Unset):
        photo (None | str | Unset):
        profile_is_complete (None | str | Unset):
        profile_pic (None | str | Unset):
        recuperation_monthly_increment (float | None | Unset):
        recuperation_start_days (float | None | Unset):
        role (int | None | Unset):
        role_display (None | str | Unset):
        rtt_monthly_increment (float | None | Unset):
        rtt_start_days (float | None | Unset):
        start_date (datetime.date | None | Unset):
        status (None | str | Unset):
        status_display (None | str | Unset):
        tags (list[int | None] | None | Unset):
        telephone (None | str | Unset):
        time_validatees (list[int | None] | None | Unset):
        time_validators (list[int | None] | None | Unset):
        timeoff_monthly_increment (float | None | Unset):
        timeoff_start_date (datetime.date | None | Unset):
        timeoff_start_days (float | None | Unset):
        timeoff_validatees (list[int | None] | None | Unset):
        timeoff_validators (list[int | None] | None | Unset):
        trips_enabled (bool | None | Unset):
        unique_identifier (None | str | Unset):
        update_url (None | str | Unset):
        user (int | None | Unset):
        week_structure_config (int | None | Unset):
        weekly_hours_limit (float | None | Unset):
        weekly_hours_overtime_limit (float | None | Unset):
    """

    pk: int | None | Unset = UNSET
    display: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    absolute_url: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    department: int | None | Unset = UNSET
    emp_type: (
        None
        | OrgUserInvitationEmpTypeType1
        | OrgUserInvitationEmpTypeType2Type1
        | OrgUserInvitationEmpTypeType3Type1
        | Unset
    ) = UNSET
    emp_type_display: None | str | Unset = UNSET
    birthday: datetime.date | None | Unset = UNSET
    can_access_blog: bool | None | Unset = UNSET
    can_access_inbound_emails: bool | None | Unset = UNSET
    can_access_outbound_emails: bool | None | Unset = UNSET
    can_access_shared_notes: bool | None | Unset = UNSET
    can_access_tasks: bool | None | Unset = UNSET
    can_enter_timeoff_for_anybody: bool | None | Unset = UNSET
    can_log_expenses: bool | None | Unset = UNSET
    can_log_expenses_on_all_projects: bool | None | Unset = UNSET
    can_log_hours_for_anybody: bool | None | Unset = UNSET
    can_manage_contacts: bool | None | Unset = UNSET
    can_modify_validated_hours: bool | None | Unset = UNSET
    contractors: list[int | None] | None | Unset = UNSET
    copy_last_week_timelogs_with_data: bool | None | Unset = UNSET
    daily_hours_limit: float | None | Unset = UNSET
    days_per_week: int | None | Unset = UNSET
    deductible_meals: float | None | Unset = UNSET
    email: None | str | Unset = UNSET
    enable_timeoff_balance_management: bool | None | Unset = UNSET
    enable_validation_management: bool | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    enters_hours: bool | None | Unset = UNSET
    enters_timeoff: bool | None | Unset = UNSET
    expenses_validatees: list[int | None] | None | Unset = UNSET
    expenses_validators: list[int | None] | None | Unset = UNSET
    first_name: None | str | Unset = UNSET
    has_access: bool | None | Unset = UNSET
    has_overtime_premium: bool | None | Unset = UNSET
    invitation: Invitation | None | Unset = UNSET
    is_active: None | str | Unset = UNSET
    is_admin: None | str | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    is_client: bool | None | Unset = UNSET
    is_guest: bool | None | Unset = UNSET
    is_present: bool | None | Unset = UNSET
    last_login: None | str | Unset = UNSET
    last_name: None | str | Unset = UNSET
    manually_enter_hours: bool | None | Unset = UNSET
    mobile: None | str | Unset = UNSET
    non_project_work_pct: float | None | Unset = UNSET
    on_payroll: bool | None | Unset = UNSET
    overtime_enabled: bool | None | Unset = UNSET
    pay_per_hour: float | None | Unset = UNSET
    pay_per_month: float | None | Unset = UNSET
    payable_per_hour: float | None | Unset = UNSET
    payroll_observations: None | str | Unset = UNSET
    payroll_team: int | None | Unset = UNSET
    payroll_team_display: None | str | Unset = UNSET
    permissionsset: int | None | Unset = UNSET
    permissionsset_display: None | str | Unset = UNSET
    photo: None | str | Unset = UNSET
    profile_is_complete: None | str | Unset = UNSET
    profile_pic: None | str | Unset = UNSET
    recuperation_monthly_increment: float | None | Unset = UNSET
    recuperation_start_days: float | None | Unset = UNSET
    role: int | None | Unset = UNSET
    role_display: None | str | Unset = UNSET
    rtt_monthly_increment: float | None | Unset = UNSET
    rtt_start_days: float | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    status: None | str | Unset = UNSET
    status_display: None | str | Unset = UNSET
    tags: list[int | None] | None | Unset = UNSET
    telephone: None | str | Unset = UNSET
    time_validatees: list[int | None] | None | Unset = UNSET
    time_validators: list[int | None] | None | Unset = UNSET
    timeoff_monthly_increment: float | None | Unset = UNSET
    timeoff_start_date: datetime.date | None | Unset = UNSET
    timeoff_start_days: float | None | Unset = UNSET
    timeoff_validatees: list[int | None] | None | Unset = UNSET
    timeoff_validators: list[int | None] | None | Unset = UNSET
    trips_enabled: bool | None | Unset = UNSET
    unique_identifier: None | str | Unset = UNSET
    update_url: None | str | Unset = UNSET
    user: int | None | Unset = UNSET
    week_structure_config: int | None | Unset = UNSET
    weekly_hours_limit: float | None | Unset = UNSET
    weekly_hours_overtime_limit: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.invitation import Invitation

        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        absolute_url: None | str | Unset
        if isinstance(self.absolute_url, Unset):
            absolute_url = UNSET
        else:
            absolute_url = self.absolute_url

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        department: int | None | Unset
        if isinstance(self.department, Unset):
            department = UNSET
        else:
            department = self.department

        emp_type: None | str | Unset
        if isinstance(self.emp_type, Unset):
            emp_type = UNSET
        elif (
            isinstance(self.emp_type, OrgUserInvitationEmpTypeType1)
            or isinstance(self.emp_type, OrgUserInvitationEmpTypeType2Type1)
            or isinstance(self.emp_type, OrgUserInvitationEmpTypeType3Type1)
        ):
            emp_type = self.emp_type.value
        else:
            emp_type = self.emp_type

        emp_type_display: None | str | Unset
        if isinstance(self.emp_type_display, Unset):
            emp_type_display = UNSET
        else:
            emp_type_display = self.emp_type_display

        birthday: None | str | Unset
        if isinstance(self.birthday, Unset):
            birthday = UNSET
        elif isinstance(self.birthday, datetime.date):
            birthday = self.birthday.isoformat()
        else:
            birthday = self.birthday

        can_access_blog: bool | None | Unset
        if isinstance(self.can_access_blog, Unset):
            can_access_blog = UNSET
        else:
            can_access_blog = self.can_access_blog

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

        can_access_shared_notes: bool | None | Unset
        if isinstance(self.can_access_shared_notes, Unset):
            can_access_shared_notes = UNSET
        else:
            can_access_shared_notes = self.can_access_shared_notes

        can_access_tasks: bool | None | Unset
        if isinstance(self.can_access_tasks, Unset):
            can_access_tasks = UNSET
        else:
            can_access_tasks = self.can_access_tasks

        can_enter_timeoff_for_anybody: bool | None | Unset
        if isinstance(self.can_enter_timeoff_for_anybody, Unset):
            can_enter_timeoff_for_anybody = UNSET
        else:
            can_enter_timeoff_for_anybody = self.can_enter_timeoff_for_anybody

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

        can_log_hours_for_anybody: bool | None | Unset
        if isinstance(self.can_log_hours_for_anybody, Unset):
            can_log_hours_for_anybody = UNSET
        else:
            can_log_hours_for_anybody = self.can_log_hours_for_anybody

        can_manage_contacts: bool | None | Unset
        if isinstance(self.can_manage_contacts, Unset):
            can_manage_contacts = UNSET
        else:
            can_manage_contacts = self.can_manage_contacts

        can_modify_validated_hours: bool | None | Unset
        if isinstance(self.can_modify_validated_hours, Unset):
            can_modify_validated_hours = UNSET
        else:
            can_modify_validated_hours = self.can_modify_validated_hours

        contractors: list[int | None] | None | Unset
        if isinstance(self.contractors, Unset):
            contractors = UNSET
        elif isinstance(self.contractors, list):
            contractors = []
            for contractors_type_0_item_data in self.contractors:
                contractors_type_0_item: int | None
                contractors_type_0_item = contractors_type_0_item_data
                contractors.append(contractors_type_0_item)

        else:
            contractors = self.contractors

        copy_last_week_timelogs_with_data: bool | None | Unset
        if isinstance(self.copy_last_week_timelogs_with_data, Unset):
            copy_last_week_timelogs_with_data = UNSET
        else:
            copy_last_week_timelogs_with_data = self.copy_last_week_timelogs_with_data

        daily_hours_limit: float | None | Unset
        if isinstance(self.daily_hours_limit, Unset):
            daily_hours_limit = UNSET
        else:
            daily_hours_limit = self.daily_hours_limit

        days_per_week: int | None | Unset
        if isinstance(self.days_per_week, Unset):
            days_per_week = UNSET
        else:
            days_per_week = self.days_per_week

        deductible_meals: float | None | Unset
        if isinstance(self.deductible_meals, Unset):
            deductible_meals = UNSET
        else:
            deductible_meals = self.deductible_meals

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        enable_timeoff_balance_management: bool | None | Unset
        if isinstance(self.enable_timeoff_balance_management, Unset):
            enable_timeoff_balance_management = UNSET
        else:
            enable_timeoff_balance_management = self.enable_timeoff_balance_management

        enable_validation_management: bool | None | Unset
        if isinstance(self.enable_validation_management, Unset):
            enable_validation_management = UNSET
        else:
            enable_validation_management = self.enable_validation_management

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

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

        expenses_validatees: list[int | None] | None | Unset
        if isinstance(self.expenses_validatees, Unset):
            expenses_validatees = UNSET
        elif isinstance(self.expenses_validatees, list):
            expenses_validatees = []
            for expenses_validatees_type_0_item_data in self.expenses_validatees:
                expenses_validatees_type_0_item: int | None
                expenses_validatees_type_0_item = expenses_validatees_type_0_item_data
                expenses_validatees.append(expenses_validatees_type_0_item)

        else:
            expenses_validatees = self.expenses_validatees

        expenses_validators: list[int | None] | None | Unset
        if isinstance(self.expenses_validators, Unset):
            expenses_validators = UNSET
        elif isinstance(self.expenses_validators, list):
            expenses_validators = []
            for expenses_validators_type_0_item_data in self.expenses_validators:
                expenses_validators_type_0_item: int | None
                expenses_validators_type_0_item = expenses_validators_type_0_item_data
                expenses_validators.append(expenses_validators_type_0_item)

        else:
            expenses_validators = self.expenses_validators

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        has_access: bool | None | Unset
        if isinstance(self.has_access, Unset):
            has_access = UNSET
        else:
            has_access = self.has_access

        has_overtime_premium: bool | None | Unset
        if isinstance(self.has_overtime_premium, Unset):
            has_overtime_premium = UNSET
        else:
            has_overtime_premium = self.has_overtime_premium

        invitation: dict[str, Any] | None | Unset
        if isinstance(self.invitation, Unset):
            invitation = UNSET
        elif isinstance(self.invitation, Invitation):
            invitation = self.invitation.to_dict()
        else:
            invitation = self.invitation

        is_active: None | str | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        is_admin: None | str | Unset
        if isinstance(self.is_admin, Unset):
            is_admin = UNSET
        else:
            is_admin = self.is_admin

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        is_client: bool | None | Unset
        if isinstance(self.is_client, Unset):
            is_client = UNSET
        else:
            is_client = self.is_client

        is_guest: bool | None | Unset
        if isinstance(self.is_guest, Unset):
            is_guest = UNSET
        else:
            is_guest = self.is_guest

        is_present: bool | None | Unset
        if isinstance(self.is_present, Unset):
            is_present = UNSET
        else:
            is_present = self.is_present

        last_login: None | str | Unset
        if isinstance(self.last_login, Unset):
            last_login = UNSET
        else:
            last_login = self.last_login

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

        manually_enter_hours: bool | None | Unset
        if isinstance(self.manually_enter_hours, Unset):
            manually_enter_hours = UNSET
        else:
            manually_enter_hours = self.manually_enter_hours

        mobile: None | str | Unset
        if isinstance(self.mobile, Unset):
            mobile = UNSET
        else:
            mobile = self.mobile

        non_project_work_pct: float | None | Unset
        if isinstance(self.non_project_work_pct, Unset):
            non_project_work_pct = UNSET
        else:
            non_project_work_pct = self.non_project_work_pct

        on_payroll: bool | None | Unset
        if isinstance(self.on_payroll, Unset):
            on_payroll = UNSET
        else:
            on_payroll = self.on_payroll

        overtime_enabled: bool | None | Unset
        if isinstance(self.overtime_enabled, Unset):
            overtime_enabled = UNSET
        else:
            overtime_enabled = self.overtime_enabled

        pay_per_hour: float | None | Unset
        if isinstance(self.pay_per_hour, Unset):
            pay_per_hour = UNSET
        else:
            pay_per_hour = self.pay_per_hour

        pay_per_month: float | None | Unset
        if isinstance(self.pay_per_month, Unset):
            pay_per_month = UNSET
        else:
            pay_per_month = self.pay_per_month

        payable_per_hour: float | None | Unset
        if isinstance(self.payable_per_hour, Unset):
            payable_per_hour = UNSET
        else:
            payable_per_hour = self.payable_per_hour

        payroll_observations: None | str | Unset
        if isinstance(self.payroll_observations, Unset):
            payroll_observations = UNSET
        else:
            payroll_observations = self.payroll_observations

        payroll_team: int | None | Unset
        if isinstance(self.payroll_team, Unset):
            payroll_team = UNSET
        else:
            payroll_team = self.payroll_team

        payroll_team_display: None | str | Unset
        if isinstance(self.payroll_team_display, Unset):
            payroll_team_display = UNSET
        else:
            payroll_team_display = self.payroll_team_display

        permissionsset: int | None | Unset
        if isinstance(self.permissionsset, Unset):
            permissionsset = UNSET
        else:
            permissionsset = self.permissionsset

        permissionsset_display: None | str | Unset
        if isinstance(self.permissionsset_display, Unset):
            permissionsset_display = UNSET
        else:
            permissionsset_display = self.permissionsset_display

        photo: None | str | Unset
        if isinstance(self.photo, Unset):
            photo = UNSET
        else:
            photo = self.photo

        profile_is_complete: None | str | Unset
        if isinstance(self.profile_is_complete, Unset):
            profile_is_complete = UNSET
        else:
            profile_is_complete = self.profile_is_complete

        profile_pic: None | str | Unset
        if isinstance(self.profile_pic, Unset):
            profile_pic = UNSET
        else:
            profile_pic = self.profile_pic

        recuperation_monthly_increment: float | None | Unset
        if isinstance(self.recuperation_monthly_increment, Unset):
            recuperation_monthly_increment = UNSET
        else:
            recuperation_monthly_increment = self.recuperation_monthly_increment

        recuperation_start_days: float | None | Unset
        if isinstance(self.recuperation_start_days, Unset):
            recuperation_start_days = UNSET
        else:
            recuperation_start_days = self.recuperation_start_days

        role: int | None | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        role_display: None | str | Unset
        if isinstance(self.role_display, Unset):
            role_display = UNSET
        else:
            role_display = self.role_display

        rtt_monthly_increment: float | None | Unset
        if isinstance(self.rtt_monthly_increment, Unset):
            rtt_monthly_increment = UNSET
        else:
            rtt_monthly_increment = self.rtt_monthly_increment

        rtt_start_days: float | None | Unset
        if isinstance(self.rtt_start_days, Unset):
            rtt_start_days = UNSET
        else:
            rtt_start_days = self.rtt_start_days

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        status_display: None | str | Unset
        if isinstance(self.status_display, Unset):
            status_display = UNSET
        else:
            status_display = self.status_display

        tags: list[int | None] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item: int | None
                tags_type_0_item = tags_type_0_item_data
                tags.append(tags_type_0_item)

        else:
            tags = self.tags

        telephone: None | str | Unset
        if isinstance(self.telephone, Unset):
            telephone = UNSET
        else:
            telephone = self.telephone

        time_validatees: list[int | None] | None | Unset
        if isinstance(self.time_validatees, Unset):
            time_validatees = UNSET
        elif isinstance(self.time_validatees, list):
            time_validatees = []
            for time_validatees_type_0_item_data in self.time_validatees:
                time_validatees_type_0_item: int | None
                time_validatees_type_0_item = time_validatees_type_0_item_data
                time_validatees.append(time_validatees_type_0_item)

        else:
            time_validatees = self.time_validatees

        time_validators: list[int | None] | None | Unset
        if isinstance(self.time_validators, Unset):
            time_validators = UNSET
        elif isinstance(self.time_validators, list):
            time_validators = []
            for time_validators_type_0_item_data in self.time_validators:
                time_validators_type_0_item: int | None
                time_validators_type_0_item = time_validators_type_0_item_data
                time_validators.append(time_validators_type_0_item)

        else:
            time_validators = self.time_validators

        timeoff_monthly_increment: float | None | Unset
        if isinstance(self.timeoff_monthly_increment, Unset):
            timeoff_monthly_increment = UNSET
        else:
            timeoff_monthly_increment = self.timeoff_monthly_increment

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

        timeoff_validatees: list[int | None] | None | Unset
        if isinstance(self.timeoff_validatees, Unset):
            timeoff_validatees = UNSET
        elif isinstance(self.timeoff_validatees, list):
            timeoff_validatees = []
            for timeoff_validatees_type_0_item_data in self.timeoff_validatees:
                timeoff_validatees_type_0_item: int | None
                timeoff_validatees_type_0_item = timeoff_validatees_type_0_item_data
                timeoff_validatees.append(timeoff_validatees_type_0_item)

        else:
            timeoff_validatees = self.timeoff_validatees

        timeoff_validators: list[int | None] | None | Unset
        if isinstance(self.timeoff_validators, Unset):
            timeoff_validators = UNSET
        elif isinstance(self.timeoff_validators, list):
            timeoff_validators = []
            for timeoff_validators_type_0_item_data in self.timeoff_validators:
                timeoff_validators_type_0_item: int | None
                timeoff_validators_type_0_item = timeoff_validators_type_0_item_data
                timeoff_validators.append(timeoff_validators_type_0_item)

        else:
            timeoff_validators = self.timeoff_validators

        trips_enabled: bool | None | Unset
        if isinstance(self.trips_enabled, Unset):
            trips_enabled = UNSET
        else:
            trips_enabled = self.trips_enabled

        unique_identifier: None | str | Unset
        if isinstance(self.unique_identifier, Unset):
            unique_identifier = UNSET
        else:
            unique_identifier = self.unique_identifier

        update_url: None | str | Unset
        if isinstance(self.update_url, Unset):
            update_url = UNSET
        else:
            update_url = self.update_url

        user: int | None | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        week_structure_config: int | None | Unset
        if isinstance(self.week_structure_config, Unset):
            week_structure_config = UNSET
        else:
            week_structure_config = self.week_structure_config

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pk is not UNSET:
            field_dict["pk"] = pk
        if display is not UNSET:
            field_dict["display"] = display
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if department is not UNSET:
            field_dict["department"] = department
        if emp_type is not UNSET:
            field_dict["emp_type"] = emp_type
        if emp_type_display is not UNSET:
            field_dict["emp_type_display"] = emp_type_display
        if birthday is not UNSET:
            field_dict["birthday"] = birthday
        if can_access_blog is not UNSET:
            field_dict["can_access_blog"] = can_access_blog
        if can_access_inbound_emails is not UNSET:
            field_dict["can_access_inbound_emails"] = can_access_inbound_emails
        if can_access_outbound_emails is not UNSET:
            field_dict["can_access_outbound_emails"] = can_access_outbound_emails
        if can_access_shared_notes is not UNSET:
            field_dict["can_access_shared_notes"] = can_access_shared_notes
        if can_access_tasks is not UNSET:
            field_dict["can_access_tasks"] = can_access_tasks
        if can_enter_timeoff_for_anybody is not UNSET:
            field_dict["can_enter_timeoff_for_anybody"] = can_enter_timeoff_for_anybody
        if can_log_expenses is not UNSET:
            field_dict["can_log_expenses"] = can_log_expenses
        if can_log_expenses_on_all_projects is not UNSET:
            field_dict["can_log_expenses_on_all_projects"] = can_log_expenses_on_all_projects
        if can_log_hours_for_anybody is not UNSET:
            field_dict["can_log_hours_for_anybody"] = can_log_hours_for_anybody
        if can_manage_contacts is not UNSET:
            field_dict["can_manage_contacts"] = can_manage_contacts
        if can_modify_validated_hours is not UNSET:
            field_dict["can_modify_validated_hours"] = can_modify_validated_hours
        if contractors is not UNSET:
            field_dict["contractors"] = contractors
        if copy_last_week_timelogs_with_data is not UNSET:
            field_dict["copy_last_week_timelogs_with_data"] = copy_last_week_timelogs_with_data
        if daily_hours_limit is not UNSET:
            field_dict["daily_hours_limit"] = daily_hours_limit
        if days_per_week is not UNSET:
            field_dict["days_per_week"] = days_per_week
        if deductible_meals is not UNSET:
            field_dict["deductible_meals"] = deductible_meals
        if email is not UNSET:
            field_dict["email"] = email
        if enable_timeoff_balance_management is not UNSET:
            field_dict["enable_timeoff_balance_management"] = enable_timeoff_balance_management
        if enable_validation_management is not UNSET:
            field_dict["enable_validation_management"] = enable_validation_management
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if enters_hours is not UNSET:
            field_dict["enters_hours"] = enters_hours
        if enters_timeoff is not UNSET:
            field_dict["enters_timeoff"] = enters_timeoff
        if expenses_validatees is not UNSET:
            field_dict["expenses_validatees"] = expenses_validatees
        if expenses_validators is not UNSET:
            field_dict["expenses_validators"] = expenses_validators
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if has_access is not UNSET:
            field_dict["has_access"] = has_access
        if has_overtime_premium is not UNSET:
            field_dict["has_overtime_premium"] = has_overtime_premium
        if invitation is not UNSET:
            field_dict["invitation"] = invitation
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if is_admin is not UNSET:
            field_dict["is_admin"] = is_admin
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if is_client is not UNSET:
            field_dict["is_client"] = is_client
        if is_guest is not UNSET:
            field_dict["is_guest"] = is_guest
        if is_present is not UNSET:
            field_dict["is_present"] = is_present
        if last_login is not UNSET:
            field_dict["last_login"] = last_login
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if manually_enter_hours is not UNSET:
            field_dict["manually_enter_hours"] = manually_enter_hours
        if mobile is not UNSET:
            field_dict["mobile"] = mobile
        if non_project_work_pct is not UNSET:
            field_dict["non_project_work_pct"] = non_project_work_pct
        if on_payroll is not UNSET:
            field_dict["on_payroll"] = on_payroll
        if overtime_enabled is not UNSET:
            field_dict["overtime_enabled"] = overtime_enabled
        if pay_per_hour is not UNSET:
            field_dict["pay_per_hour"] = pay_per_hour
        if pay_per_month is not UNSET:
            field_dict["pay_per_month"] = pay_per_month
        if payable_per_hour is not UNSET:
            field_dict["payable_per_hour"] = payable_per_hour
        if payroll_observations is not UNSET:
            field_dict["payroll_observations"] = payroll_observations
        if payroll_team is not UNSET:
            field_dict["payroll_team"] = payroll_team
        if payroll_team_display is not UNSET:
            field_dict["payroll_team_display"] = payroll_team_display
        if permissionsset is not UNSET:
            field_dict["permissionsset"] = permissionsset
        if permissionsset_display is not UNSET:
            field_dict["permissionsset_display"] = permissionsset_display
        if photo is not UNSET:
            field_dict["photo"] = photo
        if profile_is_complete is not UNSET:
            field_dict["profile_is_complete"] = profile_is_complete
        if profile_pic is not UNSET:
            field_dict["profile_pic"] = profile_pic
        if recuperation_monthly_increment is not UNSET:
            field_dict["recuperation_monthly_increment"] = recuperation_monthly_increment
        if recuperation_start_days is not UNSET:
            field_dict["recuperation_start_days"] = recuperation_start_days
        if role is not UNSET:
            field_dict["role"] = role
        if role_display is not UNSET:
            field_dict["role_display"] = role_display
        if rtt_monthly_increment is not UNSET:
            field_dict["rtt_monthly_increment"] = rtt_monthly_increment
        if rtt_start_days is not UNSET:
            field_dict["rtt_start_days"] = rtt_start_days
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if status is not UNSET:
            field_dict["status"] = status
        if status_display is not UNSET:
            field_dict["status_display"] = status_display
        if tags is not UNSET:
            field_dict["tags"] = tags
        if telephone is not UNSET:
            field_dict["telephone"] = telephone
        if time_validatees is not UNSET:
            field_dict["time_validatees"] = time_validatees
        if time_validators is not UNSET:
            field_dict["time_validators"] = time_validators
        if timeoff_monthly_increment is not UNSET:
            field_dict["timeoff_monthly_increment"] = timeoff_monthly_increment
        if timeoff_start_date is not UNSET:
            field_dict["timeoff_start_date"] = timeoff_start_date
        if timeoff_start_days is not UNSET:
            field_dict["timeoff_start_days"] = timeoff_start_days
        if timeoff_validatees is not UNSET:
            field_dict["timeoff_validatees"] = timeoff_validatees
        if timeoff_validators is not UNSET:
            field_dict["timeoff_validators"] = timeoff_validators
        if trips_enabled is not UNSET:
            field_dict["trips_enabled"] = trips_enabled
        if unique_identifier is not UNSET:
            field_dict["unique_identifier"] = unique_identifier
        if update_url is not UNSET:
            field_dict["update_url"] = update_url
        if user is not UNSET:
            field_dict["user"] = user
        if week_structure_config is not UNSET:
            field_dict["week_structure_config"] = week_structure_config
        if weekly_hours_limit is not UNSET:
            field_dict["weekly_hours_limit"] = weekly_hours_limit
        if weekly_hours_overtime_limit is not UNSET:
            field_dict["weekly_hours_overtime_limit"] = weekly_hours_overtime_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.invitation import Invitation

        d = dict(src_dict)

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_url = _parse_absolute_url(d.pop("absolute_url", UNSET))

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_department(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        department = _parse_department(d.pop("department", UNSET))

        def _parse_emp_type(
            data: object,
        ) -> (
            None
            | OrgUserInvitationEmpTypeType1
            | OrgUserInvitationEmpTypeType2Type1
            | OrgUserInvitationEmpTypeType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emp_type_type_1 = OrgUserInvitationEmpTypeType1(data)

                return emp_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emp_type_type_2_type_1 = OrgUserInvitationEmpTypeType2Type1(data)

                return emp_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emp_type_type_3_type_1 = OrgUserInvitationEmpTypeType3Type1(data)

                return emp_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | OrgUserInvitationEmpTypeType1
                | OrgUserInvitationEmpTypeType2Type1
                | OrgUserInvitationEmpTypeType3Type1
                | Unset,
                data,
            )

        emp_type = _parse_emp_type(d.pop("emp_type", UNSET))

        def _parse_emp_type_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_type_display = _parse_emp_type_display(d.pop("emp_type_display", UNSET))

        def _parse_birthday(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                birthday_type_0 = datetime.date.fromisoformat(data)

                return birthday_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        birthday = _parse_birthday(d.pop("birthday", UNSET))

        def _parse_can_access_blog(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_access_blog = _parse_can_access_blog(d.pop("can_access_blog", UNSET))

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

        def _parse_can_access_shared_notes(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_access_shared_notes = _parse_can_access_shared_notes(
            d.pop("can_access_shared_notes", UNSET)
        )

        def _parse_can_access_tasks(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_access_tasks = _parse_can_access_tasks(d.pop("can_access_tasks", UNSET))

        def _parse_can_enter_timeoff_for_anybody(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_enter_timeoff_for_anybody = _parse_can_enter_timeoff_for_anybody(
            d.pop("can_enter_timeoff_for_anybody", UNSET)
        )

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

        def _parse_can_log_hours_for_anybody(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_log_hours_for_anybody = _parse_can_log_hours_for_anybody(
            d.pop("can_log_hours_for_anybody", UNSET)
        )

        def _parse_can_manage_contacts(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_manage_contacts = _parse_can_manage_contacts(d.pop("can_manage_contacts", UNSET))

        def _parse_can_modify_validated_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_modify_validated_hours = _parse_can_modify_validated_hours(
            d.pop("can_modify_validated_hours", UNSET)
        )

        def _parse_contractors(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contractors_type_0 = []
                _contractors_type_0 = data
                for contractors_type_0_item_data in _contractors_type_0:

                    def _parse_contractors_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    contractors_type_0_item = _parse_contractors_type_0_item(
                        contractors_type_0_item_data
                    )

                    contractors_type_0.append(contractors_type_0_item)

                return contractors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        contractors = _parse_contractors(d.pop("contractors", UNSET))

        def _parse_copy_last_week_timelogs_with_data(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        copy_last_week_timelogs_with_data = _parse_copy_last_week_timelogs_with_data(
            d.pop("copy_last_week_timelogs_with_data", UNSET)
        )

        def _parse_daily_hours_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        daily_hours_limit = _parse_daily_hours_limit(d.pop("daily_hours_limit", UNSET))

        def _parse_days_per_week(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days_per_week = _parse_days_per_week(d.pop("days_per_week", UNSET))

        def _parse_deductible_meals(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        deductible_meals = _parse_deductible_meals(d.pop("deductible_meals", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_enable_timeoff_balance_management(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_timeoff_balance_management = _parse_enable_timeoff_balance_management(
            d.pop("enable_timeoff_balance_management", UNSET)
        )

        def _parse_enable_validation_management(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_validation_management = _parse_enable_validation_management(
            d.pop("enable_validation_management", UNSET)
        )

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

        def _parse_expenses_validatees(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expenses_validatees_type_0 = []
                _expenses_validatees_type_0 = data
                for expenses_validatees_type_0_item_data in _expenses_validatees_type_0:

                    def _parse_expenses_validatees_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    expenses_validatees_type_0_item = _parse_expenses_validatees_type_0_item(
                        expenses_validatees_type_0_item_data
                    )

                    expenses_validatees_type_0.append(expenses_validatees_type_0_item)

                return expenses_validatees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        expenses_validatees = _parse_expenses_validatees(d.pop("expenses_validatees", UNSET))

        def _parse_expenses_validators(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                expenses_validators_type_0 = []
                _expenses_validators_type_0 = data
                for expenses_validators_type_0_item_data in _expenses_validators_type_0:

                    def _parse_expenses_validators_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    expenses_validators_type_0_item = _parse_expenses_validators_type_0_item(
                        expenses_validators_type_0_item_data
                    )

                    expenses_validators_type_0.append(expenses_validators_type_0_item)

                return expenses_validators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        expenses_validators = _parse_expenses_validators(d.pop("expenses_validators", UNSET))

        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("first_name", UNSET))

        def _parse_has_access(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_access = _parse_has_access(d.pop("has_access", UNSET))

        def _parse_has_overtime_premium(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_overtime_premium = _parse_has_overtime_premium(d.pop("has_overtime_premium", UNSET))

        def _parse_invitation(data: object) -> Invitation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                invitation_type_1 = Invitation.from_dict(data)

                return invitation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Invitation | None | Unset, data)

        invitation = _parse_invitation(d.pop("invitation", UNSET))

        def _parse_is_active(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_is_admin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_admin = _parse_is_admin(d.pop("is_admin", UNSET))

        def _parse_is_archived(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_archived = _parse_is_archived(d.pop("is_archived", UNSET))

        def _parse_is_client(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_client = _parse_is_client(d.pop("is_client", UNSET))

        def _parse_is_guest(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_guest = _parse_is_guest(d.pop("is_guest", UNSET))

        def _parse_is_present(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_present = _parse_is_present(d.pop("is_present", UNSET))

        def _parse_last_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_login = _parse_last_login(d.pop("last_login", UNSET))

        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("last_name", UNSET))

        def _parse_manually_enter_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        manually_enter_hours = _parse_manually_enter_hours(d.pop("manually_enter_hours", UNSET))

        def _parse_mobile(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mobile = _parse_mobile(d.pop("mobile", UNSET))

        def _parse_non_project_work_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        non_project_work_pct = _parse_non_project_work_pct(d.pop("non_project_work_pct", UNSET))

        def _parse_on_payroll(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        on_payroll = _parse_on_payroll(d.pop("on_payroll", UNSET))

        def _parse_overtime_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        overtime_enabled = _parse_overtime_enabled(d.pop("overtime_enabled", UNSET))

        def _parse_pay_per_hour(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pay_per_hour = _parse_pay_per_hour(d.pop("pay_per_hour", UNSET))

        def _parse_pay_per_month(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pay_per_month = _parse_pay_per_month(d.pop("pay_per_month", UNSET))

        def _parse_payable_per_hour(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        payable_per_hour = _parse_payable_per_hour(d.pop("payable_per_hour", UNSET))

        def _parse_payroll_observations(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payroll_observations = _parse_payroll_observations(d.pop("payroll_observations", UNSET))

        def _parse_payroll_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        payroll_team = _parse_payroll_team(d.pop("payroll_team", UNSET))

        def _parse_payroll_team_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payroll_team_display = _parse_payroll_team_display(d.pop("payroll_team_display", UNSET))

        def _parse_permissionsset(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        permissionsset = _parse_permissionsset(d.pop("permissionsset", UNSET))

        def _parse_permissionsset_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        permissionsset_display = _parse_permissionsset_display(
            d.pop("permissionsset_display", UNSET)
        )

        def _parse_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo = _parse_photo(d.pop("photo", UNSET))

        def _parse_profile_is_complete(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_is_complete = _parse_profile_is_complete(d.pop("profile_is_complete", UNSET))

        def _parse_profile_pic(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_pic = _parse_profile_pic(d.pop("profile_pic", UNSET))

        def _parse_recuperation_monthly_increment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recuperation_monthly_increment = _parse_recuperation_monthly_increment(
            d.pop("recuperation_monthly_increment", UNSET)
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

        def _parse_role(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        role = _parse_role(d.pop("role", UNSET))

        def _parse_role_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role_display = _parse_role_display(d.pop("role_display", UNSET))

        def _parse_rtt_monthly_increment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rtt_monthly_increment = _parse_rtt_monthly_increment(d.pop("rtt_monthly_increment", UNSET))

        def _parse_rtt_start_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rtt_start_days = _parse_rtt_start_days(d.pop("rtt_start_days", UNSET))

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

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_status_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_display = _parse_status_display(d.pop("status_display", UNSET))

        def _parse_tags(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in _tags_type_0:

                    def _parse_tags_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    tags_type_0_item = _parse_tags_type_0_item(tags_type_0_item_data)

                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_telephone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        telephone = _parse_telephone(d.pop("telephone", UNSET))

        def _parse_time_validatees(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                time_validatees_type_0 = []
                _time_validatees_type_0 = data
                for time_validatees_type_0_item_data in _time_validatees_type_0:

                    def _parse_time_validatees_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    time_validatees_type_0_item = _parse_time_validatees_type_0_item(
                        time_validatees_type_0_item_data
                    )

                    time_validatees_type_0.append(time_validatees_type_0_item)

                return time_validatees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        time_validatees = _parse_time_validatees(d.pop("time_validatees", UNSET))

        def _parse_time_validators(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                time_validators_type_0 = []
                _time_validators_type_0 = data
                for time_validators_type_0_item_data in _time_validators_type_0:

                    def _parse_time_validators_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    time_validators_type_0_item = _parse_time_validators_type_0_item(
                        time_validators_type_0_item_data
                    )

                    time_validators_type_0.append(time_validators_type_0_item)

                return time_validators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        time_validators = _parse_time_validators(d.pop("time_validators", UNSET))

        def _parse_timeoff_monthly_increment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        timeoff_monthly_increment = _parse_timeoff_monthly_increment(
            d.pop("timeoff_monthly_increment", UNSET)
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

        def _parse_timeoff_validatees(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                timeoff_validatees_type_0 = []
                _timeoff_validatees_type_0 = data
                for timeoff_validatees_type_0_item_data in _timeoff_validatees_type_0:

                    def _parse_timeoff_validatees_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    timeoff_validatees_type_0_item = _parse_timeoff_validatees_type_0_item(
                        timeoff_validatees_type_0_item_data
                    )

                    timeoff_validatees_type_0.append(timeoff_validatees_type_0_item)

                return timeoff_validatees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        timeoff_validatees = _parse_timeoff_validatees(d.pop("timeoff_validatees", UNSET))

        def _parse_timeoff_validators(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                timeoff_validators_type_0 = []
                _timeoff_validators_type_0 = data
                for timeoff_validators_type_0_item_data in _timeoff_validators_type_0:

                    def _parse_timeoff_validators_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    timeoff_validators_type_0_item = _parse_timeoff_validators_type_0_item(
                        timeoff_validators_type_0_item_data
                    )

                    timeoff_validators_type_0.append(timeoff_validators_type_0_item)

                return timeoff_validators_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        timeoff_validators = _parse_timeoff_validators(d.pop("timeoff_validators", UNSET))

        def _parse_trips_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        trips_enabled = _parse_trips_enabled(d.pop("trips_enabled", UNSET))

        def _parse_unique_identifier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unique_identifier = _parse_unique_identifier(d.pop("unique_identifier", UNSET))

        def _parse_update_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_url = _parse_update_url(d.pop("update_url", UNSET))

        def _parse_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        def _parse_week_structure_config(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        week_structure_config = _parse_week_structure_config(d.pop("week_structure_config", UNSET))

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

        org_user_invitation = cls(
            pk=pk,
            display=display,
            display_name=display_name,
            absolute_url=absolute_url,
            api_url=api_url,
            department=department,
            emp_type=emp_type,
            emp_type_display=emp_type_display,
            birthday=birthday,
            can_access_blog=can_access_blog,
            can_access_inbound_emails=can_access_inbound_emails,
            can_access_outbound_emails=can_access_outbound_emails,
            can_access_shared_notes=can_access_shared_notes,
            can_access_tasks=can_access_tasks,
            can_enter_timeoff_for_anybody=can_enter_timeoff_for_anybody,
            can_log_expenses=can_log_expenses,
            can_log_expenses_on_all_projects=can_log_expenses_on_all_projects,
            can_log_hours_for_anybody=can_log_hours_for_anybody,
            can_manage_contacts=can_manage_contacts,
            can_modify_validated_hours=can_modify_validated_hours,
            contractors=contractors,
            copy_last_week_timelogs_with_data=copy_last_week_timelogs_with_data,
            daily_hours_limit=daily_hours_limit,
            days_per_week=days_per_week,
            deductible_meals=deductible_meals,
            email=email,
            enable_timeoff_balance_management=enable_timeoff_balance_management,
            enable_validation_management=enable_validation_management,
            end_date=end_date,
            enters_hours=enters_hours,
            enters_timeoff=enters_timeoff,
            expenses_validatees=expenses_validatees,
            expenses_validators=expenses_validators,
            first_name=first_name,
            has_access=has_access,
            has_overtime_premium=has_overtime_premium,
            invitation=invitation,
            is_active=is_active,
            is_admin=is_admin,
            is_archived=is_archived,
            is_client=is_client,
            is_guest=is_guest,
            is_present=is_present,
            last_login=last_login,
            last_name=last_name,
            manually_enter_hours=manually_enter_hours,
            mobile=mobile,
            non_project_work_pct=non_project_work_pct,
            on_payroll=on_payroll,
            overtime_enabled=overtime_enabled,
            pay_per_hour=pay_per_hour,
            pay_per_month=pay_per_month,
            payable_per_hour=payable_per_hour,
            payroll_observations=payroll_observations,
            payroll_team=payroll_team,
            payroll_team_display=payroll_team_display,
            permissionsset=permissionsset,
            permissionsset_display=permissionsset_display,
            photo=photo,
            profile_is_complete=profile_is_complete,
            profile_pic=profile_pic,
            recuperation_monthly_increment=recuperation_monthly_increment,
            recuperation_start_days=recuperation_start_days,
            role=role,
            role_display=role_display,
            rtt_monthly_increment=rtt_monthly_increment,
            rtt_start_days=rtt_start_days,
            start_date=start_date,
            status=status,
            status_display=status_display,
            tags=tags,
            telephone=telephone,
            time_validatees=time_validatees,
            time_validators=time_validators,
            timeoff_monthly_increment=timeoff_monthly_increment,
            timeoff_start_date=timeoff_start_date,
            timeoff_start_days=timeoff_start_days,
            timeoff_validatees=timeoff_validatees,
            timeoff_validators=timeoff_validators,
            trips_enabled=trips_enabled,
            unique_identifier=unique_identifier,
            update_url=update_url,
            user=user,
            week_structure_config=week_structure_config,
            weekly_hours_limit=weekly_hours_limit,
            weekly_hours_overtime_limit=weekly_hours_overtime_limit,
        )

        org_user_invitation.additional_properties = d
        return org_user_invitation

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
