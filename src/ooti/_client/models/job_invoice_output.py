from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.job_invoice_output_is_validated import JobInvoiceOutputIsValidated
from ..models.job_invoice_output_type import JobInvoiceOutputType
from ..types import UNSET, Unset

T = TypeVar("T", bound="JobInvoiceOutput")


@_attrs_define
class JobInvoiceOutput:
    """
    Attributes:
        id (int | None | Unset):
        api_url (None | str | Unset):
        absolute_url (None | str | Unset):
        display (None | str | Unset):
        job (int | None | Unset):
        orguser (int | None | Unset):
        team (int | None | Unset):
        department (int | None | Unset):
        department_display (None | str | Unset):
        orguser_display (None | str | Unset):
        orguser_detail (None | str | Unset):
        contractor (int | None | Unset):
        contractor_photo (None | str | Unset):
        contractor_display (None | str | Unset):
        contractor_detail (None | str | Unset):
        contractor_url (None | str | Unset):
        team_display (None | str | Unset):
        team_detail (None | str | Unset):
        project (int | None | Unset):
        project_display (None | str | Unset):
        project_detail (None | str | Unset):
        phases (list[int | None] | None | Unset):
        annexes (list[int | None] | None | Unset):
        job_display (None | str | Unset):
        client_amount (float | None | Unset):
        currency (int | None | Unset):
        currency_display (None | str | Unset):
        currency_detail (None | str | Unset):
        currency_rate (float | None | Unset):
        amount (None | str | Unset):
        file (None | str | Unset):
        is_validated (JobInvoiceOutputIsValidated | Unset): * `` - Aucun
            * `Y` - Validé
            * `N` - Refusé
        is_paid (bool | None | Unset):
        date_paid (datetime.date | None | Unset):
        date (datetime.date | None | Unset):
        subtotal (None | str | Unset):
        subtotal_ref (None | str | Unset):
        subtotal_project (None | str | Unset):
        tax (None | str | Unset):
        description (None | str | Unset):
        number (None | str | Unset):
        due_date (datetime.date | None | Unset):
        projects (None | str | Unset):
        type_ (JobInvoiceOutputType | Unset): * `sub` - Sous-traitant
            * `co` - Co-traitant
            * `direct-sub` - Sous-traitant payé par le client
        type_display (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    absolute_url: None | str | Unset = UNSET
    display: None | str | Unset = UNSET
    job: int | None | Unset = UNSET
    orguser: int | None | Unset = UNSET
    team: int | None | Unset = UNSET
    department: int | None | Unset = UNSET
    department_display: None | str | Unset = UNSET
    orguser_display: None | str | Unset = UNSET
    orguser_detail: None | str | Unset = UNSET
    contractor: int | None | Unset = UNSET
    contractor_photo: None | str | Unset = UNSET
    contractor_display: None | str | Unset = UNSET
    contractor_detail: None | str | Unset = UNSET
    contractor_url: None | str | Unset = UNSET
    team_display: None | str | Unset = UNSET
    team_detail: None | str | Unset = UNSET
    project: int | None | Unset = UNSET
    project_display: None | str | Unset = UNSET
    project_detail: None | str | Unset = UNSET
    phases: list[int | None] | None | Unset = UNSET
    annexes: list[int | None] | None | Unset = UNSET
    job_display: None | str | Unset = UNSET
    client_amount: float | None | Unset = UNSET
    currency: int | None | Unset = UNSET
    currency_display: None | str | Unset = UNSET
    currency_detail: None | str | Unset = UNSET
    currency_rate: float | None | Unset = UNSET
    amount: None | str | Unset = UNSET
    file: None | str | Unset = UNSET
    is_validated: JobInvoiceOutputIsValidated | Unset = UNSET
    is_paid: bool | None | Unset = UNSET
    date_paid: datetime.date | None | Unset = UNSET
    date: datetime.date | None | Unset = UNSET
    subtotal: None | str | Unset = UNSET
    subtotal_ref: None | str | Unset = UNSET
    subtotal_project: None | str | Unset = UNSET
    tax: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    number: None | str | Unset = UNSET
    due_date: datetime.date | None | Unset = UNSET
    projects: None | str | Unset = UNSET
    type_: JobInvoiceOutputType | Unset = UNSET
    type_display: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        api_url: None | str | Unset
        if isinstance(self.api_url, Unset):
            api_url = UNSET
        else:
            api_url = self.api_url

        absolute_url: None | str | Unset
        if isinstance(self.absolute_url, Unset):
            absolute_url = UNSET
        else:
            absolute_url = self.absolute_url

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        job: int | None | Unset
        if isinstance(self.job, Unset):
            job = UNSET
        else:
            job = self.job

        orguser: int | None | Unset
        if isinstance(self.orguser, Unset):
            orguser = UNSET
        else:
            orguser = self.orguser

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        department: int | None | Unset
        if isinstance(self.department, Unset):
            department = UNSET
        else:
            department = self.department

        department_display: None | str | Unset
        if isinstance(self.department_display, Unset):
            department_display = UNSET
        else:
            department_display = self.department_display

        orguser_display: None | str | Unset
        if isinstance(self.orguser_display, Unset):
            orguser_display = UNSET
        else:
            orguser_display = self.orguser_display

        orguser_detail: None | str | Unset
        if isinstance(self.orguser_detail, Unset):
            orguser_detail = UNSET
        else:
            orguser_detail = self.orguser_detail

        contractor: int | None | Unset
        if isinstance(self.contractor, Unset):
            contractor = UNSET
        else:
            contractor = self.contractor

        contractor_photo: None | str | Unset
        if isinstance(self.contractor_photo, Unset):
            contractor_photo = UNSET
        else:
            contractor_photo = self.contractor_photo

        contractor_display: None | str | Unset
        if isinstance(self.contractor_display, Unset):
            contractor_display = UNSET
        else:
            contractor_display = self.contractor_display

        contractor_detail: None | str | Unset
        if isinstance(self.contractor_detail, Unset):
            contractor_detail = UNSET
        else:
            contractor_detail = self.contractor_detail

        contractor_url: None | str | Unset
        if isinstance(self.contractor_url, Unset):
            contractor_url = UNSET
        else:
            contractor_url = self.contractor_url

        team_display: None | str | Unset
        if isinstance(self.team_display, Unset):
            team_display = UNSET
        else:
            team_display = self.team_display

        team_detail: None | str | Unset
        if isinstance(self.team_detail, Unset):
            team_detail = UNSET
        else:
            team_detail = self.team_detail

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        project_display: None | str | Unset
        if isinstance(self.project_display, Unset):
            project_display = UNSET
        else:
            project_display = self.project_display

        project_detail: None | str | Unset
        if isinstance(self.project_detail, Unset):
            project_detail = UNSET
        else:
            project_detail = self.project_detail

        phases: list[int | None] | None | Unset
        if isinstance(self.phases, Unset):
            phases = UNSET
        elif isinstance(self.phases, list):
            phases = []
            for phases_type_0_item_data in self.phases:
                phases_type_0_item: int | None
                phases_type_0_item = phases_type_0_item_data
                phases.append(phases_type_0_item)

        else:
            phases = self.phases

        annexes: list[int | None] | None | Unset
        if isinstance(self.annexes, Unset):
            annexes = UNSET
        elif isinstance(self.annexes, list):
            annexes = []
            for annexes_type_0_item_data in self.annexes:
                annexes_type_0_item: int | None
                annexes_type_0_item = annexes_type_0_item_data
                annexes.append(annexes_type_0_item)

        else:
            annexes = self.annexes

        job_display: None | str | Unset
        if isinstance(self.job_display, Unset):
            job_display = UNSET
        else:
            job_display = self.job_display

        client_amount: float | None | Unset
        if isinstance(self.client_amount, Unset):
            client_amount = UNSET
        else:
            client_amount = self.client_amount

        currency: int | None | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        currency_display: None | str | Unset
        if isinstance(self.currency_display, Unset):
            currency_display = UNSET
        else:
            currency_display = self.currency_display

        currency_detail: None | str | Unset
        if isinstance(self.currency_detail, Unset):
            currency_detail = UNSET
        else:
            currency_detail = self.currency_detail

        currency_rate: float | None | Unset
        if isinstance(self.currency_rate, Unset):
            currency_rate = UNSET
        else:
            currency_rate = self.currency_rate

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        is_validated: str | Unset = UNSET
        if not isinstance(self.is_validated, Unset):
            is_validated = self.is_validated.value

        is_paid: bool | None | Unset
        if isinstance(self.is_paid, Unset):
            is_paid = UNSET
        else:
            is_paid = self.is_paid

        date_paid: None | str | Unset
        if isinstance(self.date_paid, Unset):
            date_paid = UNSET
        elif isinstance(self.date_paid, datetime.date):
            date_paid = self.date_paid.isoformat()
        else:
            date_paid = self.date_paid

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        elif isinstance(self.date, datetime.date):
            date = self.date.isoformat()
        else:
            date = self.date

        subtotal: None | str | Unset
        if isinstance(self.subtotal, Unset):
            subtotal = UNSET
        else:
            subtotal = self.subtotal

        subtotal_ref: None | str | Unset
        if isinstance(self.subtotal_ref, Unset):
            subtotal_ref = UNSET
        else:
            subtotal_ref = self.subtotal_ref

        subtotal_project: None | str | Unset
        if isinstance(self.subtotal_project, Unset):
            subtotal_project = UNSET
        else:
            subtotal_project = self.subtotal_project

        tax: None | str | Unset
        if isinstance(self.tax, Unset):
            tax = UNSET
        else:
            tax = self.tax

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        projects: None | str | Unset
        if isinstance(self.projects, Unset):
            projects = UNSET
        else:
            projects = self.projects

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        type_display: None | str | Unset
        if isinstance(self.type_display, Unset):
            type_display = UNSET
        else:
            type_display = self.type_display

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if display is not UNSET:
            field_dict["display"] = display
        if job is not UNSET:
            field_dict["job"] = job
        if orguser is not UNSET:
            field_dict["orguser"] = orguser
        if team is not UNSET:
            field_dict["team"] = team
        if department is not UNSET:
            field_dict["department"] = department
        if department_display is not UNSET:
            field_dict["department_display"] = department_display
        if orguser_display is not UNSET:
            field_dict["orguser_display"] = orguser_display
        if orguser_detail is not UNSET:
            field_dict["orguser_detail"] = orguser_detail
        if contractor is not UNSET:
            field_dict["contractor"] = contractor
        if contractor_photo is not UNSET:
            field_dict["contractor_photo"] = contractor_photo
        if contractor_display is not UNSET:
            field_dict["contractor_display"] = contractor_display
        if contractor_detail is not UNSET:
            field_dict["contractor_detail"] = contractor_detail
        if contractor_url is not UNSET:
            field_dict["contractor_url"] = contractor_url
        if team_display is not UNSET:
            field_dict["team_display"] = team_display
        if team_detail is not UNSET:
            field_dict["team_detail"] = team_detail
        if project is not UNSET:
            field_dict["project"] = project
        if project_display is not UNSET:
            field_dict["project_display"] = project_display
        if project_detail is not UNSET:
            field_dict["project_detail"] = project_detail
        if phases is not UNSET:
            field_dict["phases"] = phases
        if annexes is not UNSET:
            field_dict["annexes"] = annexes
        if job_display is not UNSET:
            field_dict["job_display"] = job_display
        if client_amount is not UNSET:
            field_dict["client_amount"] = client_amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if currency_display is not UNSET:
            field_dict["currency_display"] = currency_display
        if currency_detail is not UNSET:
            field_dict["currency_detail"] = currency_detail
        if currency_rate is not UNSET:
            field_dict["currency_rate"] = currency_rate
        if amount is not UNSET:
            field_dict["amount"] = amount
        if file is not UNSET:
            field_dict["file"] = file
        if is_validated is not UNSET:
            field_dict["is_validated"] = is_validated
        if is_paid is not UNSET:
            field_dict["is_paid"] = is_paid
        if date_paid is not UNSET:
            field_dict["date_paid"] = date_paid
        if date is not UNSET:
            field_dict["date"] = date
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if subtotal_ref is not UNSET:
            field_dict["subtotal_ref"] = subtotal_ref
        if subtotal_project is not UNSET:
            field_dict["subtotal_project"] = subtotal_project
        if tax is not UNSET:
            field_dict["tax"] = tax
        if description is not UNSET:
            field_dict["description"] = description
        if number is not UNSET:
            field_dict["number"] = number
        if due_date is not UNSET:
            field_dict["due_date"] = due_date
        if projects is not UNSET:
            field_dict["projects"] = projects
        if type_ is not UNSET:
            field_dict["type"] = type_
        if type_display is not UNSET:
            field_dict["type_display"] = type_display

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

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_url = _parse_absolute_url(d.pop("absolute_url", UNSET))

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_job(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        job = _parse_job(d.pop("job", UNSET))

        def _parse_orguser(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        orguser = _parse_orguser(d.pop("orguser", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_department(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        department = _parse_department(d.pop("department", UNSET))

        def _parse_department_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        department_display = _parse_department_display(d.pop("department_display", UNSET))

        def _parse_orguser_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_display = _parse_orguser_display(d.pop("orguser_display", UNSET))

        def _parse_orguser_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orguser_detail = _parse_orguser_detail(d.pop("orguser_detail", UNSET))

        def _parse_contractor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        contractor = _parse_contractor(d.pop("contractor", UNSET))

        def _parse_contractor_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contractor_photo = _parse_contractor_photo(d.pop("contractor_photo", UNSET))

        def _parse_contractor_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contractor_display = _parse_contractor_display(d.pop("contractor_display", UNSET))

        def _parse_contractor_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contractor_detail = _parse_contractor_detail(d.pop("contractor_detail", UNSET))

        def _parse_contractor_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contractor_url = _parse_contractor_url(d.pop("contractor_url", UNSET))

        def _parse_team_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_display = _parse_team_display(d.pop("team_display", UNSET))

        def _parse_team_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_detail = _parse_team_detail(d.pop("team_detail", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_project_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_display = _parse_project_display(d.pop("project_display", UNSET))

        def _parse_project_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_detail = _parse_project_detail(d.pop("project_detail", UNSET))

        def _parse_phases(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                phases_type_0 = []
                _phases_type_0 = data
                for phases_type_0_item_data in _phases_type_0:

                    def _parse_phases_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    phases_type_0_item = _parse_phases_type_0_item(phases_type_0_item_data)

                    phases_type_0.append(phases_type_0_item)

                return phases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        phases = _parse_phases(d.pop("phases", UNSET))

        def _parse_annexes(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                annexes_type_0 = []
                _annexes_type_0 = data
                for annexes_type_0_item_data in _annexes_type_0:

                    def _parse_annexes_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    annexes_type_0_item = _parse_annexes_type_0_item(annexes_type_0_item_data)

                    annexes_type_0.append(annexes_type_0_item)

                return annexes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        annexes = _parse_annexes(d.pop("annexes", UNSET))

        def _parse_job_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_display = _parse_job_display(d.pop("job_display", UNSET))

        def _parse_client_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        client_amount = _parse_client_amount(d.pop("client_amount", UNSET))

        def _parse_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_currency_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_display = _parse_currency_display(d.pop("currency_display", UNSET))

        def _parse_currency_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_detail = _parse_currency_detail(d.pop("currency_detail", UNSET))

        def _parse_currency_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        currency_rate = _parse_currency_rate(d.pop("currency_rate", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_file(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file = _parse_file(d.pop("file", UNSET))

        _is_validated = d.pop("is_validated", UNSET)
        is_validated: JobInvoiceOutputIsValidated | Unset
        if isinstance(_is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = JobInvoiceOutputIsValidated(_is_validated)

        def _parse_is_paid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_paid = _parse_is_paid(d.pop("is_paid", UNSET))

        def _parse_date_paid(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_paid_type_0 = datetime.date.fromisoformat(data)

                return date_paid_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date_paid = _parse_date_paid(d.pop("date_paid", UNSET))

        def _parse_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_type_0 = datetime.date.fromisoformat(data)

                return date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date = _parse_date(d.pop("date", UNSET))

        def _parse_subtotal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtotal = _parse_subtotal(d.pop("subtotal", UNSET))

        def _parse_subtotal_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtotal_ref = _parse_subtotal_ref(d.pop("subtotal_ref", UNSET))

        def _parse_subtotal_project(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtotal_project = _parse_subtotal_project(d.pop("subtotal_project", UNSET))

        def _parse_tax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax = _parse_tax(d.pop("tax", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))

        def _parse_due_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)

                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_date = _parse_due_date(d.pop("due_date", UNSET))

        def _parse_projects(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        projects = _parse_projects(d.pop("projects", UNSET))

        _type_ = d.pop("type", UNSET)
        type_: JobInvoiceOutputType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = JobInvoiceOutputType(_type_)

        def _parse_type_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_display = _parse_type_display(d.pop("type_display", UNSET))

        job_invoice_output = cls(
            id=id,
            api_url=api_url,
            absolute_url=absolute_url,
            display=display,
            job=job,
            orguser=orguser,
            team=team,
            department=department,
            department_display=department_display,
            orguser_display=orguser_display,
            orguser_detail=orguser_detail,
            contractor=contractor,
            contractor_photo=contractor_photo,
            contractor_display=contractor_display,
            contractor_detail=contractor_detail,
            contractor_url=contractor_url,
            team_display=team_display,
            team_detail=team_detail,
            project=project,
            project_display=project_display,
            project_detail=project_detail,
            phases=phases,
            annexes=annexes,
            job_display=job_display,
            client_amount=client_amount,
            currency=currency,
            currency_display=currency_display,
            currency_detail=currency_detail,
            currency_rate=currency_rate,
            amount=amount,
            file=file,
            is_validated=is_validated,
            is_paid=is_paid,
            date_paid=date_paid,
            date=date,
            subtotal=subtotal,
            subtotal_ref=subtotal_ref,
            subtotal_project=subtotal_project,
            tax=tax,
            description=description,
            number=number,
            due_date=due_date,
            projects=projects,
            type_=type_,
            type_display=type_display,
        )

        job_invoice_output.additional_properties = d
        return job_invoice_output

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
