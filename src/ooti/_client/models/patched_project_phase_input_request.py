from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.patched_project_phase_input_request_fee_calculation_method import (
    PatchedProjectPhaseInputRequestFeeCalculationMethod,
)
from ..models.patched_project_phase_input_request_forecast_type import (
    PatchedProjectPhaseInputRequestForecastType,
)
from ..models.patched_project_phase_input_request_progress_calculation_method import (
    PatchedProjectPhaseInputRequestProgressCalculationMethod,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedProjectPhaseInputRequest")


@_attrs_define
class PatchedProjectPhaseInputRequest:
    """
    Attributes:
        base_production_fees (float | None | Unset):
        base_production_fees_mockup (float | None | Unset):
        base_production_fees_project (float | None | Unset):
        billed_mockup_progress (float | None | Unset):
        billed_project_progress (float | None | Unset):
        contractor_fees (float | None | Unset):
        custom_color (None | str | Unset):
        dependants (list[int | None] | None | Unset):
        dependency (int | None | Unset):
        description (None | str | Unset):
        doc_fees_mockup (float | None | Unset):
        doc_fees_project (float | None | Unset):
        end_date (datetime.date | None | Unset):
        end_date_initial (datetime.date | None | Unset):
        end_date_mockup (datetime.date | None | Unset):
        end_date_mockup_initial (datetime.date | None | Unset):
        enter_hours (bool | None | Unset):
        fee_calculation_method (PatchedProjectPhaseInputRequestFeeCalculationMethod | Unset): * `fees_pct` - % des
            honoraires
            * `costs_pct` - % des coûts
            * `amount` - Montant
            * `subphases` - Somme des sous-phases
        fee_project (int | None | Unset):
        forecast_ruleset (int | None | Unset):
        forecast_type (PatchedProjectPhaseInputRequestForecastType | Unset): * `mirror_production` - copie du planning
            * `at_delivery` - À livraison
            * `custom` - Personnalisé
            * `custom_dynamic` - Personnalisé dynamique
            * `forecast_ruleset` - La règle de prévision est définie
        has_deliverables (bool | None | Unset):
        independent_dates (bool | None | Unset):
        independent_info (bool | None | Unset):
        independent_progress (bool | None | Unset):
        in_timeline (bool | None | Unset):
        is_advance (bool | None | Unset):
        is_cost_for_master (bool | None | Unset):
        in_budget (bool | None | Unset):
        is_immediate (bool | None | Unset):
        is_revisable (bool | None | Unset):
        library (int | None | Unset):
        master (int | None | Unset):
        mockup_pct (float | None | Unset):
        name (None | str | Unset):
        name_en (None | str | Unset):
        name_fr (None | str | Unset):
        pct (float | None | Unset):
        plan_code (None | str | Unset):
        planning_notes (None | str | Unset):
        production_fees (float | None | Unset):
        progress (float | None | Unset):
        progress_billed (float | None | Unset):
        progress_calculation_method (PatchedProjectPhaseInputRequestProgressCalculationMethod | Unset): * `revisions` -
            Révisions
            * `deliverables` - Livrables
            * `simple_average` - Moyenne simple
            * `weighted_average` - Moyenne pondérée
            * `budget` - Budget
        progress_mockup (float | None | Unset):
        progress_mockup_valid (float | None | Unset):
        progress_project (float | None | Unset):
        progress_project_valid (float | None | Unset):
        progress_valid (float | None | Unset):
        shortname (None | str | Unset):
        shortname_en (None | str | Unset):
        shortname_fr (None | str | Unset):
        start_date (datetime.date | None | Unset):
        start_date_initial (datetime.date | None | Unset):
        start_date_mockup (datetime.date | None | Unset):
        start_date_mockup_initial (datetime.date | None | Unset):
        tax_code (int | None | Unset):
        tax_codes (list[int | None] | None | Unset):
        total_fees (float | None | Unset):
    """

    base_production_fees: float | None | Unset = UNSET
    base_production_fees_mockup: float | None | Unset = UNSET
    base_production_fees_project: float | None | Unset = UNSET
    billed_mockup_progress: float | None | Unset = UNSET
    billed_project_progress: float | None | Unset = UNSET
    contractor_fees: float | None | Unset = UNSET
    custom_color: None | str | Unset = UNSET
    dependants: list[int | None] | None | Unset = UNSET
    dependency: int | None | Unset = UNSET
    description: None | str | Unset = UNSET
    doc_fees_mockup: float | None | Unset = UNSET
    doc_fees_project: float | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    end_date_initial: datetime.date | None | Unset = UNSET
    end_date_mockup: datetime.date | None | Unset = UNSET
    end_date_mockup_initial: datetime.date | None | Unset = UNSET
    enter_hours: bool | None | Unset = UNSET
    fee_calculation_method: PatchedProjectPhaseInputRequestFeeCalculationMethod | Unset = UNSET
    fee_project: int | None | Unset = UNSET
    forecast_ruleset: int | None | Unset = UNSET
    forecast_type: PatchedProjectPhaseInputRequestForecastType | Unset = UNSET
    has_deliverables: bool | None | Unset = UNSET
    independent_dates: bool | None | Unset = UNSET
    independent_info: bool | None | Unset = UNSET
    independent_progress: bool | None | Unset = UNSET
    in_timeline: bool | None | Unset = UNSET
    is_advance: bool | None | Unset = UNSET
    is_cost_for_master: bool | None | Unset = UNSET
    in_budget: bool | None | Unset = UNSET
    is_immediate: bool | None | Unset = UNSET
    is_revisable: bool | None | Unset = UNSET
    library: int | None | Unset = UNSET
    master: int | None | Unset = UNSET
    mockup_pct: float | None | Unset = UNSET
    name: None | str | Unset = UNSET
    name_en: None | str | Unset = UNSET
    name_fr: None | str | Unset = UNSET
    pct: float | None | Unset = UNSET
    plan_code: None | str | Unset = UNSET
    planning_notes: None | str | Unset = UNSET
    production_fees: float | None | Unset = UNSET
    progress: float | None | Unset = UNSET
    progress_billed: float | None | Unset = UNSET
    progress_calculation_method: (
        PatchedProjectPhaseInputRequestProgressCalculationMethod | Unset
    ) = UNSET
    progress_mockup: float | None | Unset = UNSET
    progress_mockup_valid: float | None | Unset = UNSET
    progress_project: float | None | Unset = UNSET
    progress_project_valid: float | None | Unset = UNSET
    progress_valid: float | None | Unset = UNSET
    shortname: None | str | Unset = UNSET
    shortname_en: None | str | Unset = UNSET
    shortname_fr: None | str | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    start_date_initial: datetime.date | None | Unset = UNSET
    start_date_mockup: datetime.date | None | Unset = UNSET
    start_date_mockup_initial: datetime.date | None | Unset = UNSET
    tax_code: int | None | Unset = UNSET
    tax_codes: list[int | None] | None | Unset = UNSET
    total_fees: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base_production_fees: float | None | Unset
        if isinstance(self.base_production_fees, Unset):
            base_production_fees = UNSET
        else:
            base_production_fees = self.base_production_fees

        base_production_fees_mockup: float | None | Unset
        if isinstance(self.base_production_fees_mockup, Unset):
            base_production_fees_mockup = UNSET
        else:
            base_production_fees_mockup = self.base_production_fees_mockup

        base_production_fees_project: float | None | Unset
        if isinstance(self.base_production_fees_project, Unset):
            base_production_fees_project = UNSET
        else:
            base_production_fees_project = self.base_production_fees_project

        billed_mockup_progress: float | None | Unset
        if isinstance(self.billed_mockup_progress, Unset):
            billed_mockup_progress = UNSET
        else:
            billed_mockup_progress = self.billed_mockup_progress

        billed_project_progress: float | None | Unset
        if isinstance(self.billed_project_progress, Unset):
            billed_project_progress = UNSET
        else:
            billed_project_progress = self.billed_project_progress

        contractor_fees: float | None | Unset
        if isinstance(self.contractor_fees, Unset):
            contractor_fees = UNSET
        else:
            contractor_fees = self.contractor_fees

        custom_color: None | str | Unset
        if isinstance(self.custom_color, Unset):
            custom_color = UNSET
        else:
            custom_color = self.custom_color

        dependants: list[int | None] | None | Unset
        if isinstance(self.dependants, Unset):
            dependants = UNSET
        elif isinstance(self.dependants, list):
            dependants = []
            for dependants_type_0_item_data in self.dependants:
                dependants_type_0_item: int | None
                dependants_type_0_item = dependants_type_0_item_data
                dependants.append(dependants_type_0_item)

        else:
            dependants = self.dependants

        dependency: int | None | Unset
        if isinstance(self.dependency, Unset):
            dependency = UNSET
        else:
            dependency = self.dependency

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        doc_fees_mockup: float | None | Unset
        if isinstance(self.doc_fees_mockup, Unset):
            doc_fees_mockup = UNSET
        else:
            doc_fees_mockup = self.doc_fees_mockup

        doc_fees_project: float | None | Unset
        if isinstance(self.doc_fees_project, Unset):
            doc_fees_project = UNSET
        else:
            doc_fees_project = self.doc_fees_project

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        end_date_initial: None | str | Unset
        if isinstance(self.end_date_initial, Unset):
            end_date_initial = UNSET
        elif isinstance(self.end_date_initial, datetime.date):
            end_date_initial = self.end_date_initial.isoformat()
        else:
            end_date_initial = self.end_date_initial

        end_date_mockup: None | str | Unset
        if isinstance(self.end_date_mockup, Unset):
            end_date_mockup = UNSET
        elif isinstance(self.end_date_mockup, datetime.date):
            end_date_mockup = self.end_date_mockup.isoformat()
        else:
            end_date_mockup = self.end_date_mockup

        end_date_mockup_initial: None | str | Unset
        if isinstance(self.end_date_mockup_initial, Unset):
            end_date_mockup_initial = UNSET
        elif isinstance(self.end_date_mockup_initial, datetime.date):
            end_date_mockup_initial = self.end_date_mockup_initial.isoformat()
        else:
            end_date_mockup_initial = self.end_date_mockup_initial

        enter_hours: bool | None | Unset
        if isinstance(self.enter_hours, Unset):
            enter_hours = UNSET
        else:
            enter_hours = self.enter_hours

        fee_calculation_method: str | Unset = UNSET
        if not isinstance(self.fee_calculation_method, Unset):
            fee_calculation_method = self.fee_calculation_method.value

        fee_project: int | None | Unset
        if isinstance(self.fee_project, Unset):
            fee_project = UNSET
        else:
            fee_project = self.fee_project

        forecast_ruleset: int | None | Unset
        if isinstance(self.forecast_ruleset, Unset):
            forecast_ruleset = UNSET
        else:
            forecast_ruleset = self.forecast_ruleset

        forecast_type: str | Unset = UNSET
        if not isinstance(self.forecast_type, Unset):
            forecast_type = self.forecast_type.value

        has_deliverables: bool | None | Unset
        if isinstance(self.has_deliverables, Unset):
            has_deliverables = UNSET
        else:
            has_deliverables = self.has_deliverables

        independent_dates: bool | None | Unset
        if isinstance(self.independent_dates, Unset):
            independent_dates = UNSET
        else:
            independent_dates = self.independent_dates

        independent_info: bool | None | Unset
        if isinstance(self.independent_info, Unset):
            independent_info = UNSET
        else:
            independent_info = self.independent_info

        independent_progress: bool | None | Unset
        if isinstance(self.independent_progress, Unset):
            independent_progress = UNSET
        else:
            independent_progress = self.independent_progress

        in_timeline: bool | None | Unset
        if isinstance(self.in_timeline, Unset):
            in_timeline = UNSET
        else:
            in_timeline = self.in_timeline

        is_advance: bool | None | Unset
        if isinstance(self.is_advance, Unset):
            is_advance = UNSET
        else:
            is_advance = self.is_advance

        is_cost_for_master: bool | None | Unset
        if isinstance(self.is_cost_for_master, Unset):
            is_cost_for_master = UNSET
        else:
            is_cost_for_master = self.is_cost_for_master

        in_budget: bool | None | Unset
        if isinstance(self.in_budget, Unset):
            in_budget = UNSET
        else:
            in_budget = self.in_budget

        is_immediate: bool | None | Unset
        if isinstance(self.is_immediate, Unset):
            is_immediate = UNSET
        else:
            is_immediate = self.is_immediate

        is_revisable: bool | None | Unset
        if isinstance(self.is_revisable, Unset):
            is_revisable = UNSET
        else:
            is_revisable = self.is_revisable

        library: int | None | Unset
        if isinstance(self.library, Unset):
            library = UNSET
        else:
            library = self.library

        master: int | None | Unset
        if isinstance(self.master, Unset):
            master = UNSET
        else:
            master = self.master

        mockup_pct: float | None | Unset
        if isinstance(self.mockup_pct, Unset):
            mockup_pct = UNSET
        else:
            mockup_pct = self.mockup_pct

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        name_en: None | str | Unset
        if isinstance(self.name_en, Unset):
            name_en = UNSET
        else:
            name_en = self.name_en

        name_fr: None | str | Unset
        if isinstance(self.name_fr, Unset):
            name_fr = UNSET
        else:
            name_fr = self.name_fr

        pct: float | None | Unset
        if isinstance(self.pct, Unset):
            pct = UNSET
        else:
            pct = self.pct

        plan_code: None | str | Unset
        if isinstance(self.plan_code, Unset):
            plan_code = UNSET
        else:
            plan_code = self.plan_code

        planning_notes: None | str | Unset
        if isinstance(self.planning_notes, Unset):
            planning_notes = UNSET
        else:
            planning_notes = self.planning_notes

        production_fees: float | None | Unset
        if isinstance(self.production_fees, Unset):
            production_fees = UNSET
        else:
            production_fees = self.production_fees

        progress: float | None | Unset
        if isinstance(self.progress, Unset):
            progress = UNSET
        else:
            progress = self.progress

        progress_billed: float | None | Unset
        if isinstance(self.progress_billed, Unset):
            progress_billed = UNSET
        else:
            progress_billed = self.progress_billed

        progress_calculation_method: str | Unset = UNSET
        if not isinstance(self.progress_calculation_method, Unset):
            progress_calculation_method = self.progress_calculation_method.value

        progress_mockup: float | None | Unset
        if isinstance(self.progress_mockup, Unset):
            progress_mockup = UNSET
        else:
            progress_mockup = self.progress_mockup

        progress_mockup_valid: float | None | Unset
        if isinstance(self.progress_mockup_valid, Unset):
            progress_mockup_valid = UNSET
        else:
            progress_mockup_valid = self.progress_mockup_valid

        progress_project: float | None | Unset
        if isinstance(self.progress_project, Unset):
            progress_project = UNSET
        else:
            progress_project = self.progress_project

        progress_project_valid: float | None | Unset
        if isinstance(self.progress_project_valid, Unset):
            progress_project_valid = UNSET
        else:
            progress_project_valid = self.progress_project_valid

        progress_valid: float | None | Unset
        if isinstance(self.progress_valid, Unset):
            progress_valid = UNSET
        else:
            progress_valid = self.progress_valid

        shortname: None | str | Unset
        if isinstance(self.shortname, Unset):
            shortname = UNSET
        else:
            shortname = self.shortname

        shortname_en: None | str | Unset
        if isinstance(self.shortname_en, Unset):
            shortname_en = UNSET
        else:
            shortname_en = self.shortname_en

        shortname_fr: None | str | Unset
        if isinstance(self.shortname_fr, Unset):
            shortname_fr = UNSET
        else:
            shortname_fr = self.shortname_fr

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        start_date_initial: None | str | Unset
        if isinstance(self.start_date_initial, Unset):
            start_date_initial = UNSET
        elif isinstance(self.start_date_initial, datetime.date):
            start_date_initial = self.start_date_initial.isoformat()
        else:
            start_date_initial = self.start_date_initial

        start_date_mockup: None | str | Unset
        if isinstance(self.start_date_mockup, Unset):
            start_date_mockup = UNSET
        elif isinstance(self.start_date_mockup, datetime.date):
            start_date_mockup = self.start_date_mockup.isoformat()
        else:
            start_date_mockup = self.start_date_mockup

        start_date_mockup_initial: None | str | Unset
        if isinstance(self.start_date_mockup_initial, Unset):
            start_date_mockup_initial = UNSET
        elif isinstance(self.start_date_mockup_initial, datetime.date):
            start_date_mockup_initial = self.start_date_mockup_initial.isoformat()
        else:
            start_date_mockup_initial = self.start_date_mockup_initial

        tax_code: int | None | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

        tax_codes: list[int | None] | None | Unset
        if isinstance(self.tax_codes, Unset):
            tax_codes = UNSET
        elif isinstance(self.tax_codes, list):
            tax_codes = []
            for tax_codes_type_0_item_data in self.tax_codes:
                tax_codes_type_0_item: int | None
                tax_codes_type_0_item = tax_codes_type_0_item_data
                tax_codes.append(tax_codes_type_0_item)

        else:
            tax_codes = self.tax_codes

        total_fees: float | None | Unset
        if isinstance(self.total_fees, Unset):
            total_fees = UNSET
        else:
            total_fees = self.total_fees

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if base_production_fees is not UNSET:
            field_dict["base_production_fees"] = base_production_fees
        if base_production_fees_mockup is not UNSET:
            field_dict["base_production_fees_mockup"] = base_production_fees_mockup
        if base_production_fees_project is not UNSET:
            field_dict["base_production_fees_project"] = base_production_fees_project
        if billed_mockup_progress is not UNSET:
            field_dict["billed_mockup_progress"] = billed_mockup_progress
        if billed_project_progress is not UNSET:
            field_dict["billed_project_progress"] = billed_project_progress
        if contractor_fees is not UNSET:
            field_dict["contractor_fees"] = contractor_fees
        if custom_color is not UNSET:
            field_dict["custom_color"] = custom_color
        if dependants is not UNSET:
            field_dict["dependants"] = dependants
        if dependency is not UNSET:
            field_dict["dependency"] = dependency
        if description is not UNSET:
            field_dict["description"] = description
        if doc_fees_mockup is not UNSET:
            field_dict["doc_fees_mockup"] = doc_fees_mockup
        if doc_fees_project is not UNSET:
            field_dict["doc_fees_project"] = doc_fees_project
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if end_date_initial is not UNSET:
            field_dict["end_date_initial"] = end_date_initial
        if end_date_mockup is not UNSET:
            field_dict["end_date_mockup"] = end_date_mockup
        if end_date_mockup_initial is not UNSET:
            field_dict["end_date_mockup_initial"] = end_date_mockup_initial
        if enter_hours is not UNSET:
            field_dict["enter_hours"] = enter_hours
        if fee_calculation_method is not UNSET:
            field_dict["fee_calculation_method"] = fee_calculation_method
        if fee_project is not UNSET:
            field_dict["fee_project"] = fee_project
        if forecast_ruleset is not UNSET:
            field_dict["forecast_ruleset"] = forecast_ruleset
        if forecast_type is not UNSET:
            field_dict["forecast_type"] = forecast_type
        if has_deliverables is not UNSET:
            field_dict["has_deliverables"] = has_deliverables
        if independent_dates is not UNSET:
            field_dict["independent_dates"] = independent_dates
        if independent_info is not UNSET:
            field_dict["independent_info"] = independent_info
        if independent_progress is not UNSET:
            field_dict["independent_progress"] = independent_progress
        if in_timeline is not UNSET:
            field_dict["in_timeline"] = in_timeline
        if is_advance is not UNSET:
            field_dict["is_advance"] = is_advance
        if is_cost_for_master is not UNSET:
            field_dict["is_cost_for_master"] = is_cost_for_master
        if in_budget is not UNSET:
            field_dict["in_budget"] = in_budget
        if is_immediate is not UNSET:
            field_dict["is_immediate"] = is_immediate
        if is_revisable is not UNSET:
            field_dict["is_revisable"] = is_revisable
        if library is not UNSET:
            field_dict["library"] = library
        if master is not UNSET:
            field_dict["master"] = master
        if mockup_pct is not UNSET:
            field_dict["mockup_pct"] = mockup_pct
        if name is not UNSET:
            field_dict["name"] = name
        if name_en is not UNSET:
            field_dict["name_en"] = name_en
        if name_fr is not UNSET:
            field_dict["name_fr"] = name_fr
        if pct is not UNSET:
            field_dict["pct"] = pct
        if plan_code is not UNSET:
            field_dict["plan_code"] = plan_code
        if planning_notes is not UNSET:
            field_dict["planning_notes"] = planning_notes
        if production_fees is not UNSET:
            field_dict["production_fees"] = production_fees
        if progress is not UNSET:
            field_dict["progress"] = progress
        if progress_billed is not UNSET:
            field_dict["progress_billed"] = progress_billed
        if progress_calculation_method is not UNSET:
            field_dict["progress_calculation_method"] = progress_calculation_method
        if progress_mockup is not UNSET:
            field_dict["progress_mockup"] = progress_mockup
        if progress_mockup_valid is not UNSET:
            field_dict["progress_mockup_valid"] = progress_mockup_valid
        if progress_project is not UNSET:
            field_dict["progress_project"] = progress_project
        if progress_project_valid is not UNSET:
            field_dict["progress_project_valid"] = progress_project_valid
        if progress_valid is not UNSET:
            field_dict["progress_valid"] = progress_valid
        if shortname is not UNSET:
            field_dict["shortname"] = shortname
        if shortname_en is not UNSET:
            field_dict["shortname_en"] = shortname_en
        if shortname_fr is not UNSET:
            field_dict["shortname_fr"] = shortname_fr
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if start_date_initial is not UNSET:
            field_dict["start_date_initial"] = start_date_initial
        if start_date_mockup is not UNSET:
            field_dict["start_date_mockup"] = start_date_mockup
        if start_date_mockup_initial is not UNSET:
            field_dict["start_date_mockup_initial"] = start_date_mockup_initial
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if tax_codes is not UNSET:
            field_dict["tax_codes"] = tax_codes
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_base_production_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        base_production_fees = _parse_base_production_fees(d.pop("base_production_fees", UNSET))

        def _parse_base_production_fees_mockup(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        base_production_fees_mockup = _parse_base_production_fees_mockup(
            d.pop("base_production_fees_mockup", UNSET)
        )

        def _parse_base_production_fees_project(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        base_production_fees_project = _parse_base_production_fees_project(
            d.pop("base_production_fees_project", UNSET)
        )

        def _parse_billed_mockup_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        billed_mockup_progress = _parse_billed_mockup_progress(
            d.pop("billed_mockup_progress", UNSET)
        )

        def _parse_billed_project_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        billed_project_progress = _parse_billed_project_progress(
            d.pop("billed_project_progress", UNSET)
        )

        def _parse_contractor_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        contractor_fees = _parse_contractor_fees(d.pop("contractor_fees", UNSET))

        def _parse_custom_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_color = _parse_custom_color(d.pop("custom_color", UNSET))

        def _parse_dependants(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dependants_type_0 = []
                _dependants_type_0 = data
                for dependants_type_0_item_data in _dependants_type_0:

                    def _parse_dependants_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    dependants_type_0_item = _parse_dependants_type_0_item(
                        dependants_type_0_item_data
                    )

                    dependants_type_0.append(dependants_type_0_item)

                return dependants_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        dependants = _parse_dependants(d.pop("dependants", UNSET))

        def _parse_dependency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dependency = _parse_dependency(d.pop("dependency", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_doc_fees_mockup(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        doc_fees_mockup = _parse_doc_fees_mockup(d.pop("doc_fees_mockup", UNSET))

        def _parse_doc_fees_project(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        doc_fees_project = _parse_doc_fees_project(d.pop("doc_fees_project", UNSET))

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

        def _parse_end_date_initial(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_initial_type_0 = datetime.date.fromisoformat(data)

                return end_date_initial_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date_initial = _parse_end_date_initial(d.pop("end_date_initial", UNSET))

        def _parse_end_date_mockup(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_mockup_type_0 = datetime.date.fromisoformat(data)

                return end_date_mockup_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date_mockup = _parse_end_date_mockup(d.pop("end_date_mockup", UNSET))

        def _parse_end_date_mockup_initial(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_mockup_initial_type_0 = datetime.date.fromisoformat(data)

                return end_date_mockup_initial_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date_mockup_initial = _parse_end_date_mockup_initial(
            d.pop("end_date_mockup_initial", UNSET)
        )

        def _parse_enter_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enter_hours = _parse_enter_hours(d.pop("enter_hours", UNSET))

        _fee_calculation_method = d.pop("fee_calculation_method", UNSET)
        fee_calculation_method: PatchedProjectPhaseInputRequestFeeCalculationMethod | Unset
        if isinstance(_fee_calculation_method, Unset):
            fee_calculation_method = UNSET
        else:
            fee_calculation_method = PatchedProjectPhaseInputRequestFeeCalculationMethod(
                _fee_calculation_method
            )

        def _parse_fee_project(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fee_project = _parse_fee_project(d.pop("fee_project", UNSET))

        def _parse_forecast_ruleset(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        forecast_ruleset = _parse_forecast_ruleset(d.pop("forecast_ruleset", UNSET))

        _forecast_type = d.pop("forecast_type", UNSET)
        forecast_type: PatchedProjectPhaseInputRequestForecastType | Unset
        if isinstance(_forecast_type, Unset):
            forecast_type = UNSET
        else:
            forecast_type = PatchedProjectPhaseInputRequestForecastType(_forecast_type)

        def _parse_has_deliverables(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_deliverables = _parse_has_deliverables(d.pop("has_deliverables", UNSET))

        def _parse_independent_dates(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        independent_dates = _parse_independent_dates(d.pop("independent_dates", UNSET))

        def _parse_independent_info(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        independent_info = _parse_independent_info(d.pop("independent_info", UNSET))

        def _parse_independent_progress(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        independent_progress = _parse_independent_progress(d.pop("independent_progress", UNSET))

        def _parse_in_timeline(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        in_timeline = _parse_in_timeline(d.pop("in_timeline", UNSET))

        def _parse_is_advance(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_advance = _parse_is_advance(d.pop("is_advance", UNSET))

        def _parse_is_cost_for_master(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_cost_for_master = _parse_is_cost_for_master(d.pop("is_cost_for_master", UNSET))

        def _parse_in_budget(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        in_budget = _parse_in_budget(d.pop("in_budget", UNSET))

        def _parse_is_immediate(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_immediate = _parse_is_immediate(d.pop("is_immediate", UNSET))

        def _parse_is_revisable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_revisable = _parse_is_revisable(d.pop("is_revisable", UNSET))

        def _parse_library(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        library = _parse_library(d.pop("library", UNSET))

        def _parse_master(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        master = _parse_master(d.pop("master", UNSET))

        def _parse_mockup_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mockup_pct = _parse_mockup_pct(d.pop("mockup_pct", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_name_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_en = _parse_name_en(d.pop("name_en", UNSET))

        def _parse_name_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_fr = _parse_name_fr(d.pop("name_fr", UNSET))

        def _parse_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pct = _parse_pct(d.pop("pct", UNSET))

        def _parse_plan_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_code = _parse_plan_code(d.pop("plan_code", UNSET))

        def _parse_planning_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        planning_notes = _parse_planning_notes(d.pop("planning_notes", UNSET))

        def _parse_production_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        production_fees = _parse_production_fees(d.pop("production_fees", UNSET))

        def _parse_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress = _parse_progress(d.pop("progress", UNSET))

        def _parse_progress_billed(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress_billed = _parse_progress_billed(d.pop("progress_billed", UNSET))

        _progress_calculation_method = d.pop("progress_calculation_method", UNSET)
        progress_calculation_method: (
            PatchedProjectPhaseInputRequestProgressCalculationMethod | Unset
        )
        if isinstance(_progress_calculation_method, Unset):
            progress_calculation_method = UNSET
        else:
            progress_calculation_method = PatchedProjectPhaseInputRequestProgressCalculationMethod(
                _progress_calculation_method
            )

        def _parse_progress_mockup(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress_mockup = _parse_progress_mockup(d.pop("progress_mockup", UNSET))

        def _parse_progress_mockup_valid(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress_mockup_valid = _parse_progress_mockup_valid(d.pop("progress_mockup_valid", UNSET))

        def _parse_progress_project(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress_project = _parse_progress_project(d.pop("progress_project", UNSET))

        def _parse_progress_project_valid(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress_project_valid = _parse_progress_project_valid(
            d.pop("progress_project_valid", UNSET)
        )

        def _parse_progress_valid(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress_valid = _parse_progress_valid(d.pop("progress_valid", UNSET))

        def _parse_shortname(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shortname = _parse_shortname(d.pop("shortname", UNSET))

        def _parse_shortname_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shortname_en = _parse_shortname_en(d.pop("shortname_en", UNSET))

        def _parse_shortname_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shortname_fr = _parse_shortname_fr(d.pop("shortname_fr", UNSET))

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

        def _parse_start_date_initial(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_initial_type_0 = datetime.date.fromisoformat(data)

                return start_date_initial_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date_initial = _parse_start_date_initial(d.pop("start_date_initial", UNSET))

        def _parse_start_date_mockup(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_mockup_type_0 = datetime.date.fromisoformat(data)

                return start_date_mockup_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date_mockup = _parse_start_date_mockup(d.pop("start_date_mockup", UNSET))

        def _parse_start_date_mockup_initial(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_mockup_initial_type_0 = datetime.date.fromisoformat(data)

                return start_date_mockup_initial_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date_mockup_initial = _parse_start_date_mockup_initial(
            d.pop("start_date_mockup_initial", UNSET)
        )

        def _parse_tax_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tax_code = _parse_tax_code(d.pop("tax_code", UNSET))

        def _parse_tax_codes(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tax_codes_type_0 = []
                _tax_codes_type_0 = data
                for tax_codes_type_0_item_data in _tax_codes_type_0:

                    def _parse_tax_codes_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    tax_codes_type_0_item = _parse_tax_codes_type_0_item(tax_codes_type_0_item_data)

                    tax_codes_type_0.append(tax_codes_type_0_item)

                return tax_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        tax_codes = _parse_tax_codes(d.pop("tax_codes", UNSET))

        def _parse_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_fees = _parse_total_fees(d.pop("total_fees", UNSET))

        patched_project_phase_input_request = cls(
            base_production_fees=base_production_fees,
            base_production_fees_mockup=base_production_fees_mockup,
            base_production_fees_project=base_production_fees_project,
            billed_mockup_progress=billed_mockup_progress,
            billed_project_progress=billed_project_progress,
            contractor_fees=contractor_fees,
            custom_color=custom_color,
            dependants=dependants,
            dependency=dependency,
            description=description,
            doc_fees_mockup=doc_fees_mockup,
            doc_fees_project=doc_fees_project,
            end_date=end_date,
            end_date_initial=end_date_initial,
            end_date_mockup=end_date_mockup,
            end_date_mockup_initial=end_date_mockup_initial,
            enter_hours=enter_hours,
            fee_calculation_method=fee_calculation_method,
            fee_project=fee_project,
            forecast_ruleset=forecast_ruleset,
            forecast_type=forecast_type,
            has_deliverables=has_deliverables,
            independent_dates=independent_dates,
            independent_info=independent_info,
            independent_progress=independent_progress,
            in_timeline=in_timeline,
            is_advance=is_advance,
            is_cost_for_master=is_cost_for_master,
            in_budget=in_budget,
            is_immediate=is_immediate,
            is_revisable=is_revisable,
            library=library,
            master=master,
            mockup_pct=mockup_pct,
            name=name,
            name_en=name_en,
            name_fr=name_fr,
            pct=pct,
            plan_code=plan_code,
            planning_notes=planning_notes,
            production_fees=production_fees,
            progress=progress,
            progress_billed=progress_billed,
            progress_calculation_method=progress_calculation_method,
            progress_mockup=progress_mockup,
            progress_mockup_valid=progress_mockup_valid,
            progress_project=progress_project,
            progress_project_valid=progress_project_valid,
            progress_valid=progress_valid,
            shortname=shortname,
            shortname_en=shortname_en,
            shortname_fr=shortname_fr,
            start_date=start_date,
            start_date_initial=start_date_initial,
            start_date_mockup=start_date_mockup,
            start_date_mockup_initial=start_date_mockup_initial,
            tax_code=tax_code,
            tax_codes=tax_codes,
            total_fees=total_fees,
        )

        patched_project_phase_input_request.additional_properties = d
        return patched_project_phase_input_request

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
