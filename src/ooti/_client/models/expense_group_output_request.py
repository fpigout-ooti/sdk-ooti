from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.expense_group_output_request_is_validated import ExpenseGroupOutputRequestIsValidated
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExpenseGroupOutputRequest")


@_attrs_define
class ExpenseGroupOutputRequest:
    """
    Attributes:
        code (None | str | Unset):
        description (None | str | Unset):
        is_billed (bool | None | Unset):
        is_reimbursed (bool | None | Unset):
        is_validated (ExpenseGroupOutputRequestIsValidated | Unset): * `` - Aucun
            * `Y` - Validé
            * `N` - Refusé
        is_treated (bool | None | Unset):
        is_draft (bool | None | Unset):
        project (int | None | Unset):
        team (int | None | Unset):
        reimburse_date (datetime.date | None | Unset):
        is_agency_cost (bool | None | Unset):
        sage_id (None | str | Unset):
        requested_on (datetime.date | None | Unset):
        is_signed (bool | None | Unset):
        validated_by (int | None | Unset):
        validated_on (datetime.date | None | Unset):
    """

    code: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    is_billed: bool | None | Unset = UNSET
    is_reimbursed: bool | None | Unset = UNSET
    is_validated: ExpenseGroupOutputRequestIsValidated | Unset = UNSET
    is_treated: bool | None | Unset = UNSET
    is_draft: bool | None | Unset = UNSET
    project: int | None | Unset = UNSET
    team: int | None | Unset = UNSET
    reimburse_date: datetime.date | None | Unset = UNSET
    is_agency_cost: bool | None | Unset = UNSET
    sage_id: None | str | Unset = UNSET
    requested_on: datetime.date | None | Unset = UNSET
    is_signed: bool | None | Unset = UNSET
    validated_by: int | None | Unset = UNSET
    validated_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_billed: bool | None | Unset
        if isinstance(self.is_billed, Unset):
            is_billed = UNSET
        else:
            is_billed = self.is_billed

        is_reimbursed: bool | None | Unset
        if isinstance(self.is_reimbursed, Unset):
            is_reimbursed = UNSET
        else:
            is_reimbursed = self.is_reimbursed

        is_validated: str | Unset = UNSET
        if not isinstance(self.is_validated, Unset):
            is_validated = self.is_validated.value

        is_treated: bool | None | Unset
        if isinstance(self.is_treated, Unset):
            is_treated = UNSET
        else:
            is_treated = self.is_treated

        is_draft: bool | None | Unset
        if isinstance(self.is_draft, Unset):
            is_draft = UNSET
        else:
            is_draft = self.is_draft

        project: int | None | Unset
        if isinstance(self.project, Unset):
            project = UNSET
        else:
            project = self.project

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        reimburse_date: None | str | Unset
        if isinstance(self.reimburse_date, Unset):
            reimburse_date = UNSET
        elif isinstance(self.reimburse_date, datetime.date):
            reimburse_date = self.reimburse_date.isoformat()
        else:
            reimburse_date = self.reimburse_date

        is_agency_cost: bool | None | Unset
        if isinstance(self.is_agency_cost, Unset):
            is_agency_cost = UNSET
        else:
            is_agency_cost = self.is_agency_cost

        sage_id: None | str | Unset
        if isinstance(self.sage_id, Unset):
            sage_id = UNSET
        else:
            sage_id = self.sage_id

        requested_on: None | str | Unset
        if isinstance(self.requested_on, Unset):
            requested_on = UNSET
        elif isinstance(self.requested_on, datetime.date):
            requested_on = self.requested_on.isoformat()
        else:
            requested_on = self.requested_on

        is_signed: bool | None | Unset
        if isinstance(self.is_signed, Unset):
            is_signed = UNSET
        else:
            is_signed = self.is_signed

        validated_by: int | None | Unset
        if isinstance(self.validated_by, Unset):
            validated_by = UNSET
        else:
            validated_by = self.validated_by

        validated_on: None | str | Unset
        if isinstance(self.validated_on, Unset):
            validated_on = UNSET
        elif isinstance(self.validated_on, datetime.date):
            validated_on = self.validated_on.isoformat()
        else:
            validated_on = self.validated_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if description is not UNSET:
            field_dict["description"] = description
        if is_billed is not UNSET:
            field_dict["is_billed"] = is_billed
        if is_reimbursed is not UNSET:
            field_dict["is_reimbursed"] = is_reimbursed
        if is_validated is not UNSET:
            field_dict["is_validated"] = is_validated
        if is_treated is not UNSET:
            field_dict["is_treated"] = is_treated
        if is_draft is not UNSET:
            field_dict["is_draft"] = is_draft
        if project is not UNSET:
            field_dict["project"] = project
        if team is not UNSET:
            field_dict["team"] = team
        if reimburse_date is not UNSET:
            field_dict["reimburse_date"] = reimburse_date
        if is_agency_cost is not UNSET:
            field_dict["is_agency_cost"] = is_agency_cost
        if sage_id is not UNSET:
            field_dict["sage_id"] = sage_id
        if requested_on is not UNSET:
            field_dict["requested_on"] = requested_on
        if is_signed is not UNSET:
            field_dict["is_signed"] = is_signed
        if validated_by is not UNSET:
            field_dict["validated_by"] = validated_by
        if validated_on is not UNSET:
            field_dict["validated_on"] = validated_on

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_is_billed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_billed = _parse_is_billed(d.pop("is_billed", UNSET))

        def _parse_is_reimbursed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_reimbursed = _parse_is_reimbursed(d.pop("is_reimbursed", UNSET))

        _is_validated = d.pop("is_validated", UNSET)
        is_validated: ExpenseGroupOutputRequestIsValidated | Unset
        if isinstance(_is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = ExpenseGroupOutputRequestIsValidated(_is_validated)

        def _parse_is_treated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_treated = _parse_is_treated(d.pop("is_treated", UNSET))

        def _parse_is_draft(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_draft = _parse_is_draft(d.pop("is_draft", UNSET))

        def _parse_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        project = _parse_project(d.pop("project", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_reimburse_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reimburse_date_type_0 = datetime.date.fromisoformat(data)

                return reimburse_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        reimburse_date = _parse_reimburse_date(d.pop("reimburse_date", UNSET))

        def _parse_is_agency_cost(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_agency_cost = _parse_is_agency_cost(d.pop("is_agency_cost", UNSET))

        def _parse_sage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sage_id = _parse_sage_id(d.pop("sage_id", UNSET))

        def _parse_requested_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_on_type_0 = datetime.date.fromisoformat(data)

                return requested_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        requested_on = _parse_requested_on(d.pop("requested_on", UNSET))

        def _parse_is_signed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_signed = _parse_is_signed(d.pop("is_signed", UNSET))

        def _parse_validated_by(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        validated_by = _parse_validated_by(d.pop("validated_by", UNSET))

        def _parse_validated_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                validated_on_type_0 = datetime.date.fromisoformat(data)

                return validated_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        validated_on = _parse_validated_on(d.pop("validated_on", UNSET))

        expense_group_output_request = cls(
            code=code,
            description=description,
            is_billed=is_billed,
            is_reimbursed=is_reimbursed,
            is_validated=is_validated,
            is_treated=is_treated,
            is_draft=is_draft,
            project=project,
            team=team,
            reimburse_date=reimburse_date,
            is_agency_cost=is_agency_cost,
            sage_id=sage_id,
            requested_on=requested_on,
            is_signed=is_signed,
            validated_by=validated_by,
            validated_on=validated_on,
        )

        expense_group_output_request.additional_properties = d
        return expense_group_output_request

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
