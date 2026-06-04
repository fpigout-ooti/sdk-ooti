from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_phase_projections_output_fee_calculation_method import (
    ProjectPhaseProjectionsOutputFeeCalculationMethod,
)
from ..models.project_phase_projections_output_forecast_type import (
    ProjectPhaseProjectionsOutputForecastType,
)
from ..models.project_phase_projections_output_progress_calculation_method import (
    ProjectPhaseProjectionsOutputProgressCalculationMethod,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.phase_month import PhaseMonth
    from ..models.project_user_phase import ProjectUserPhase
    from ..models.role_phase import RolePhase


T = TypeVar("T", bound="ProjectPhaseProjectionsOutput")


@_attrs_define
class ProjectPhaseProjectionsOutput:
    """
    Attributes:
        id (int | None | Unset):
        api_url (None | str | Unset):
        dependency_display (None | str | Unset):
        dependants (list[int | None] | None | Unset):
        name_display (None | str | Unset):
        name (None | str | Unset):
        order (int | None | Unset):
        start_date (datetime.date | None | Unset):
        end_date (datetime.date | None | Unset):
        start_date_initial (datetime.date | None | Unset):
        end_date_initial (datetime.date | None | Unset):
        start_date_mockup (datetime.date | None | Unset):
        end_date_mockup (datetime.date | None | Unset):
        start_date_mockup_initial (datetime.date | None | Unset):
        end_date_mockup_initial (datetime.date | None | Unset):
        pct_total (None | str | Unset):
        mockup_pct_total (None | str | Unset):
        pct_total_all_years (None | str | Unset):
        mockup_pct_total_all_years (None | str | Unset):
        is_planned (None | str | Unset):
        is_assigned (None | str | Unset):
        in_budget (bool | None | Unset):
        is_valid_planning (bool | None | Unset):
        is_valid_projection (bool | None | Unset):
        months_aligned_with_planning_dates (bool | None | Unset):
        has_alert (None | str | Unset):
        is_immediate (bool | None | Unset):
        jan (None | str | Unset):
        feb (None | str | Unset):
        mar (None | str | Unset):
        apr (None | str | Unset):
        may (None | str | Unset):
        jun (None | str | Unset):
        jul (None | str | Unset):
        aug (None | str | Unset):
        sep (None | str | Unset):
        oct_ (None | str | Unset):
        nov (None | str | Unset):
        dec (None | str | Unset):
        months (list[None | PhaseMonth] | None | Unset):
        user_relations (list[None | ProjectUserPhase] | None | Unset):
        role_relations (list[None | RolePhase] | None | Unset):
        mockup_assignment_is_planned (None | str | Unset):
        project_assignment_is_planned (None | str | Unset):
        mockup_production_is_planned (None | str | Unset):
        project_production_is_planned (None | str | Unset):
        advanced_planning_enabled (bool | None | Unset):
        in_timeline (bool | None | Unset):
        shortname (None | str | Unset):
        forecast_type (ProjectPhaseProjectionsOutputForecastType | Unset): * `mirror_production` - copie du planning
            * `at_delivery` - À livraison
            * `custom` - Personnalisé
            * `custom_dynamic` - Personnalisé dynamique
            * `forecast_ruleset` - La règle de prévision est définie
        forecast_type_display (None | str | Unset):
        forecast_ruleset (int | None | Unset):
        planning_notes (None | str | Unset):
        tax_rate (float | None | Unset):
        master (int | None | Unset):
        master_display (None | str | Unset):
        independent_progress (bool | None | Unset):
        independent_dates (bool | None | Unset):
        independent_info (bool | None | Unset):
        is_cost_for_master (bool | None | Unset):
        enter_hours (bool | None | Unset):
        fee_calculation_method (ProjectPhaseProjectionsOutputFeeCalculationMethod | Unset): * `fees_pct` - % des
            honoraires
            * `costs_pct` - % des coûts
            * `amount` - Montant
            * `subphases` - Somme des sous-phases
        fee_calculation_method_display (None | str | Unset):
        progress_calculation_method (ProjectPhaseProjectionsOutputProgressCalculationMethod | Unset): * `revisions` -
            Révisions
            * `deliverables` - Livrables
            * `simple_average` - Moyenne simple
            * `weighted_average` - Moyenne pondérée
            * `budget` - Budget
        progress_calculation_method_display (None | str | Unset):
        is_advance (bool | None | Unset):
        budget_used (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    api_url: None | str | Unset = UNSET
    dependency_display: None | str | Unset = UNSET
    dependants: list[int | None] | None | Unset = UNSET
    name_display: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    order: int | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    start_date_initial: datetime.date | None | Unset = UNSET
    end_date_initial: datetime.date | None | Unset = UNSET
    start_date_mockup: datetime.date | None | Unset = UNSET
    end_date_mockup: datetime.date | None | Unset = UNSET
    start_date_mockup_initial: datetime.date | None | Unset = UNSET
    end_date_mockup_initial: datetime.date | None | Unset = UNSET
    pct_total: None | str | Unset = UNSET
    mockup_pct_total: None | str | Unset = UNSET
    pct_total_all_years: None | str | Unset = UNSET
    mockup_pct_total_all_years: None | str | Unset = UNSET
    is_planned: None | str | Unset = UNSET
    is_assigned: None | str | Unset = UNSET
    in_budget: bool | None | Unset = UNSET
    is_valid_planning: bool | None | Unset = UNSET
    is_valid_projection: bool | None | Unset = UNSET
    months_aligned_with_planning_dates: bool | None | Unset = UNSET
    has_alert: None | str | Unset = UNSET
    is_immediate: bool | None | Unset = UNSET
    jan: None | str | Unset = UNSET
    feb: None | str | Unset = UNSET
    mar: None | str | Unset = UNSET
    apr: None | str | Unset = UNSET
    may: None | str | Unset = UNSET
    jun: None | str | Unset = UNSET
    jul: None | str | Unset = UNSET
    aug: None | str | Unset = UNSET
    sep: None | str | Unset = UNSET
    oct_: None | str | Unset = UNSET
    nov: None | str | Unset = UNSET
    dec: None | str | Unset = UNSET
    months: list[None | PhaseMonth] | None | Unset = UNSET
    user_relations: list[None | ProjectUserPhase] | None | Unset = UNSET
    role_relations: list[None | RolePhase] | None | Unset = UNSET
    mockup_assignment_is_planned: None | str | Unset = UNSET
    project_assignment_is_planned: None | str | Unset = UNSET
    mockup_production_is_planned: None | str | Unset = UNSET
    project_production_is_planned: None | str | Unset = UNSET
    advanced_planning_enabled: bool | None | Unset = UNSET
    in_timeline: bool | None | Unset = UNSET
    shortname: None | str | Unset = UNSET
    forecast_type: ProjectPhaseProjectionsOutputForecastType | Unset = UNSET
    forecast_type_display: None | str | Unset = UNSET
    forecast_ruleset: int | None | Unset = UNSET
    planning_notes: None | str | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    master: int | None | Unset = UNSET
    master_display: None | str | Unset = UNSET
    independent_progress: bool | None | Unset = UNSET
    independent_dates: bool | None | Unset = UNSET
    independent_info: bool | None | Unset = UNSET
    is_cost_for_master: bool | None | Unset = UNSET
    enter_hours: bool | None | Unset = UNSET
    fee_calculation_method: ProjectPhaseProjectionsOutputFeeCalculationMethod | Unset = UNSET
    fee_calculation_method_display: None | str | Unset = UNSET
    progress_calculation_method: ProjectPhaseProjectionsOutputProgressCalculationMethod | Unset = (
        UNSET
    )
    progress_calculation_method_display: None | str | Unset = UNSET
    is_advance: bool | None | Unset = UNSET
    budget_used: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.phase_month import PhaseMonth
        from ..models.project_user_phase import ProjectUserPhase
        from ..models.role_phase import RolePhase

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

        dependency_display: None | str | Unset
        if isinstance(self.dependency_display, Unset):
            dependency_display = UNSET
        else:
            dependency_display = self.dependency_display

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

        name_display: None | str | Unset
        if isinstance(self.name_display, Unset):
            name_display = UNSET
        else:
            name_display = self.name_display

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        start_date_initial: None | str | Unset
        if isinstance(self.start_date_initial, Unset):
            start_date_initial = UNSET
        elif isinstance(self.start_date_initial, datetime.date):
            start_date_initial = self.start_date_initial.isoformat()
        else:
            start_date_initial = self.start_date_initial

        end_date_initial: None | str | Unset
        if isinstance(self.end_date_initial, Unset):
            end_date_initial = UNSET
        elif isinstance(self.end_date_initial, datetime.date):
            end_date_initial = self.end_date_initial.isoformat()
        else:
            end_date_initial = self.end_date_initial

        start_date_mockup: None | str | Unset
        if isinstance(self.start_date_mockup, Unset):
            start_date_mockup = UNSET
        elif isinstance(self.start_date_mockup, datetime.date):
            start_date_mockup = self.start_date_mockup.isoformat()
        else:
            start_date_mockup = self.start_date_mockup

        end_date_mockup: None | str | Unset
        if isinstance(self.end_date_mockup, Unset):
            end_date_mockup = UNSET
        elif isinstance(self.end_date_mockup, datetime.date):
            end_date_mockup = self.end_date_mockup.isoformat()
        else:
            end_date_mockup = self.end_date_mockup

        start_date_mockup_initial: None | str | Unset
        if isinstance(self.start_date_mockup_initial, Unset):
            start_date_mockup_initial = UNSET
        elif isinstance(self.start_date_mockup_initial, datetime.date):
            start_date_mockup_initial = self.start_date_mockup_initial.isoformat()
        else:
            start_date_mockup_initial = self.start_date_mockup_initial

        end_date_mockup_initial: None | str | Unset
        if isinstance(self.end_date_mockup_initial, Unset):
            end_date_mockup_initial = UNSET
        elif isinstance(self.end_date_mockup_initial, datetime.date):
            end_date_mockup_initial = self.end_date_mockup_initial.isoformat()
        else:
            end_date_mockup_initial = self.end_date_mockup_initial

        pct_total: None | str | Unset
        if isinstance(self.pct_total, Unset):
            pct_total = UNSET
        else:
            pct_total = self.pct_total

        mockup_pct_total: None | str | Unset
        if isinstance(self.mockup_pct_total, Unset):
            mockup_pct_total = UNSET
        else:
            mockup_pct_total = self.mockup_pct_total

        pct_total_all_years: None | str | Unset
        if isinstance(self.pct_total_all_years, Unset):
            pct_total_all_years = UNSET
        else:
            pct_total_all_years = self.pct_total_all_years

        mockup_pct_total_all_years: None | str | Unset
        if isinstance(self.mockup_pct_total_all_years, Unset):
            mockup_pct_total_all_years = UNSET
        else:
            mockup_pct_total_all_years = self.mockup_pct_total_all_years

        is_planned: None | str | Unset
        if isinstance(self.is_planned, Unset):
            is_planned = UNSET
        else:
            is_planned = self.is_planned

        is_assigned: None | str | Unset
        if isinstance(self.is_assigned, Unset):
            is_assigned = UNSET
        else:
            is_assigned = self.is_assigned

        in_budget: bool | None | Unset
        if isinstance(self.in_budget, Unset):
            in_budget = UNSET
        else:
            in_budget = self.in_budget

        is_valid_planning: bool | None | Unset
        if isinstance(self.is_valid_planning, Unset):
            is_valid_planning = UNSET
        else:
            is_valid_planning = self.is_valid_planning

        is_valid_projection: bool | None | Unset
        if isinstance(self.is_valid_projection, Unset):
            is_valid_projection = UNSET
        else:
            is_valid_projection = self.is_valid_projection

        months_aligned_with_planning_dates: bool | None | Unset
        if isinstance(self.months_aligned_with_planning_dates, Unset):
            months_aligned_with_planning_dates = UNSET
        else:
            months_aligned_with_planning_dates = self.months_aligned_with_planning_dates

        has_alert: None | str | Unset
        if isinstance(self.has_alert, Unset):
            has_alert = UNSET
        else:
            has_alert = self.has_alert

        is_immediate: bool | None | Unset
        if isinstance(self.is_immediate, Unset):
            is_immediate = UNSET
        else:
            is_immediate = self.is_immediate

        jan: None | str | Unset
        if isinstance(self.jan, Unset):
            jan = UNSET
        else:
            jan = self.jan

        feb: None | str | Unset
        if isinstance(self.feb, Unset):
            feb = UNSET
        else:
            feb = self.feb

        mar: None | str | Unset
        if isinstance(self.mar, Unset):
            mar = UNSET
        else:
            mar = self.mar

        apr: None | str | Unset
        if isinstance(self.apr, Unset):
            apr = UNSET
        else:
            apr = self.apr

        may: None | str | Unset
        if isinstance(self.may, Unset):
            may = UNSET
        else:
            may = self.may

        jun: None | str | Unset
        if isinstance(self.jun, Unset):
            jun = UNSET
        else:
            jun = self.jun

        jul: None | str | Unset
        if isinstance(self.jul, Unset):
            jul = UNSET
        else:
            jul = self.jul

        aug: None | str | Unset
        if isinstance(self.aug, Unset):
            aug = UNSET
        else:
            aug = self.aug

        sep: None | str | Unset
        if isinstance(self.sep, Unset):
            sep = UNSET
        else:
            sep = self.sep

        oct_: None | str | Unset
        if isinstance(self.oct_, Unset):
            oct_ = UNSET
        else:
            oct_ = self.oct_

        nov: None | str | Unset
        if isinstance(self.nov, Unset):
            nov = UNSET
        else:
            nov = self.nov

        dec: None | str | Unset
        if isinstance(self.dec, Unset):
            dec = UNSET
        else:
            dec = self.dec

        months: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.months, Unset):
            months = UNSET
        elif isinstance(self.months, list):
            months = []
            for months_type_0_item_data in self.months:
                months_type_0_item: dict[str, Any] | None
                if isinstance(months_type_0_item_data, PhaseMonth):
                    months_type_0_item = months_type_0_item_data.to_dict()
                else:
                    months_type_0_item = months_type_0_item_data
                months.append(months_type_0_item)

        else:
            months = self.months

        user_relations: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.user_relations, Unset):
            user_relations = UNSET
        elif isinstance(self.user_relations, list):
            user_relations = []
            for user_relations_type_0_item_data in self.user_relations:
                user_relations_type_0_item: dict[str, Any] | None
                if isinstance(user_relations_type_0_item_data, ProjectUserPhase):
                    user_relations_type_0_item = user_relations_type_0_item_data.to_dict()
                else:
                    user_relations_type_0_item = user_relations_type_0_item_data
                user_relations.append(user_relations_type_0_item)

        else:
            user_relations = self.user_relations

        role_relations: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.role_relations, Unset):
            role_relations = UNSET
        elif isinstance(self.role_relations, list):
            role_relations = []
            for role_relations_type_0_item_data in self.role_relations:
                role_relations_type_0_item: dict[str, Any] | None
                if isinstance(role_relations_type_0_item_data, RolePhase):
                    role_relations_type_0_item = role_relations_type_0_item_data.to_dict()
                else:
                    role_relations_type_0_item = role_relations_type_0_item_data
                role_relations.append(role_relations_type_0_item)

        else:
            role_relations = self.role_relations

        mockup_assignment_is_planned: None | str | Unset
        if isinstance(self.mockup_assignment_is_planned, Unset):
            mockup_assignment_is_planned = UNSET
        else:
            mockup_assignment_is_planned = self.mockup_assignment_is_planned

        project_assignment_is_planned: None | str | Unset
        if isinstance(self.project_assignment_is_planned, Unset):
            project_assignment_is_planned = UNSET
        else:
            project_assignment_is_planned = self.project_assignment_is_planned

        mockup_production_is_planned: None | str | Unset
        if isinstance(self.mockup_production_is_planned, Unset):
            mockup_production_is_planned = UNSET
        else:
            mockup_production_is_planned = self.mockup_production_is_planned

        project_production_is_planned: None | str | Unset
        if isinstance(self.project_production_is_planned, Unset):
            project_production_is_planned = UNSET
        else:
            project_production_is_planned = self.project_production_is_planned

        advanced_planning_enabled: bool | None | Unset
        if isinstance(self.advanced_planning_enabled, Unset):
            advanced_planning_enabled = UNSET
        else:
            advanced_planning_enabled = self.advanced_planning_enabled

        in_timeline: bool | None | Unset
        if isinstance(self.in_timeline, Unset):
            in_timeline = UNSET
        else:
            in_timeline = self.in_timeline

        shortname: None | str | Unset
        if isinstance(self.shortname, Unset):
            shortname = UNSET
        else:
            shortname = self.shortname

        forecast_type: str | Unset = UNSET
        if not isinstance(self.forecast_type, Unset):
            forecast_type = self.forecast_type.value

        forecast_type_display: None | str | Unset
        if isinstance(self.forecast_type_display, Unset):
            forecast_type_display = UNSET
        else:
            forecast_type_display = self.forecast_type_display

        forecast_ruleset: int | None | Unset
        if isinstance(self.forecast_ruleset, Unset):
            forecast_ruleset = UNSET
        else:
            forecast_ruleset = self.forecast_ruleset

        planning_notes: None | str | Unset
        if isinstance(self.planning_notes, Unset):
            planning_notes = UNSET
        else:
            planning_notes = self.planning_notes

        tax_rate: float | None | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

        master: int | None | Unset
        if isinstance(self.master, Unset):
            master = UNSET
        else:
            master = self.master

        master_display: None | str | Unset
        if isinstance(self.master_display, Unset):
            master_display = UNSET
        else:
            master_display = self.master_display

        independent_progress: bool | None | Unset
        if isinstance(self.independent_progress, Unset):
            independent_progress = UNSET
        else:
            independent_progress = self.independent_progress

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

        is_cost_for_master: bool | None | Unset
        if isinstance(self.is_cost_for_master, Unset):
            is_cost_for_master = UNSET
        else:
            is_cost_for_master = self.is_cost_for_master

        enter_hours: bool | None | Unset
        if isinstance(self.enter_hours, Unset):
            enter_hours = UNSET
        else:
            enter_hours = self.enter_hours

        fee_calculation_method: str | Unset = UNSET
        if not isinstance(self.fee_calculation_method, Unset):
            fee_calculation_method = self.fee_calculation_method.value

        fee_calculation_method_display: None | str | Unset
        if isinstance(self.fee_calculation_method_display, Unset):
            fee_calculation_method_display = UNSET
        else:
            fee_calculation_method_display = self.fee_calculation_method_display

        progress_calculation_method: str | Unset = UNSET
        if not isinstance(self.progress_calculation_method, Unset):
            progress_calculation_method = self.progress_calculation_method.value

        progress_calculation_method_display: None | str | Unset
        if isinstance(self.progress_calculation_method_display, Unset):
            progress_calculation_method_display = UNSET
        else:
            progress_calculation_method_display = self.progress_calculation_method_display

        is_advance: bool | None | Unset
        if isinstance(self.is_advance, Unset):
            is_advance = UNSET
        else:
            is_advance = self.is_advance

        budget_used: None | str | Unset
        if isinstance(self.budget_used, Unset):
            budget_used = UNSET
        else:
            budget_used = self.budget_used

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if dependency_display is not UNSET:
            field_dict["dependency_display"] = dependency_display
        if dependants is not UNSET:
            field_dict["dependants"] = dependants
        if name_display is not UNSET:
            field_dict["name_display"] = name_display
        if name is not UNSET:
            field_dict["name"] = name
        if order is not UNSET:
            field_dict["order"] = order
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if start_date_initial is not UNSET:
            field_dict["start_date_initial"] = start_date_initial
        if end_date_initial is not UNSET:
            field_dict["end_date_initial"] = end_date_initial
        if start_date_mockup is not UNSET:
            field_dict["start_date_mockup"] = start_date_mockup
        if end_date_mockup is not UNSET:
            field_dict["end_date_mockup"] = end_date_mockup
        if start_date_mockup_initial is not UNSET:
            field_dict["start_date_mockup_initial"] = start_date_mockup_initial
        if end_date_mockup_initial is not UNSET:
            field_dict["end_date_mockup_initial"] = end_date_mockup_initial
        if pct_total is not UNSET:
            field_dict["pct_total"] = pct_total
        if mockup_pct_total is not UNSET:
            field_dict["mockup_pct_total"] = mockup_pct_total
        if pct_total_all_years is not UNSET:
            field_dict["pct_total_all_years"] = pct_total_all_years
        if mockup_pct_total_all_years is not UNSET:
            field_dict["mockup_pct_total_all_years"] = mockup_pct_total_all_years
        if is_planned is not UNSET:
            field_dict["is_planned"] = is_planned
        if is_assigned is not UNSET:
            field_dict["is_assigned"] = is_assigned
        if in_budget is not UNSET:
            field_dict["in_budget"] = in_budget
        if is_valid_planning is not UNSET:
            field_dict["is_valid_planning"] = is_valid_planning
        if is_valid_projection is not UNSET:
            field_dict["is_valid_projection"] = is_valid_projection
        if months_aligned_with_planning_dates is not UNSET:
            field_dict["months_aligned_with_planning_dates"] = months_aligned_with_planning_dates
        if has_alert is not UNSET:
            field_dict["has_alert"] = has_alert
        if is_immediate is not UNSET:
            field_dict["is_immediate"] = is_immediate
        if jan is not UNSET:
            field_dict["jan"] = jan
        if feb is not UNSET:
            field_dict["feb"] = feb
        if mar is not UNSET:
            field_dict["mar"] = mar
        if apr is not UNSET:
            field_dict["apr"] = apr
        if may is not UNSET:
            field_dict["may"] = may
        if jun is not UNSET:
            field_dict["jun"] = jun
        if jul is not UNSET:
            field_dict["jul"] = jul
        if aug is not UNSET:
            field_dict["aug"] = aug
        if sep is not UNSET:
            field_dict["sep"] = sep
        if oct_ is not UNSET:
            field_dict["oct"] = oct_
        if nov is not UNSET:
            field_dict["nov"] = nov
        if dec is not UNSET:
            field_dict["dec"] = dec
        if months is not UNSET:
            field_dict["months"] = months
        if user_relations is not UNSET:
            field_dict["user_relations"] = user_relations
        if role_relations is not UNSET:
            field_dict["role_relations"] = role_relations
        if mockup_assignment_is_planned is not UNSET:
            field_dict["mockup_assignment_is_planned"] = mockup_assignment_is_planned
        if project_assignment_is_planned is not UNSET:
            field_dict["project_assignment_is_planned"] = project_assignment_is_planned
        if mockup_production_is_planned is not UNSET:
            field_dict["mockup_production_is_planned"] = mockup_production_is_planned
        if project_production_is_planned is not UNSET:
            field_dict["project_production_is_planned"] = project_production_is_planned
        if advanced_planning_enabled is not UNSET:
            field_dict["advanced_planning_enabled"] = advanced_planning_enabled
        if in_timeline is not UNSET:
            field_dict["in_timeline"] = in_timeline
        if shortname is not UNSET:
            field_dict["shortname"] = shortname
        if forecast_type is not UNSET:
            field_dict["forecast_type"] = forecast_type
        if forecast_type_display is not UNSET:
            field_dict["forecast_type_display"] = forecast_type_display
        if forecast_ruleset is not UNSET:
            field_dict["forecast_ruleset"] = forecast_ruleset
        if planning_notes is not UNSET:
            field_dict["planning_notes"] = planning_notes
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if master is not UNSET:
            field_dict["master"] = master
        if master_display is not UNSET:
            field_dict["master_display"] = master_display
        if independent_progress is not UNSET:
            field_dict["independent_progress"] = independent_progress
        if independent_dates is not UNSET:
            field_dict["independent_dates"] = independent_dates
        if independent_info is not UNSET:
            field_dict["independent_info"] = independent_info
        if is_cost_for_master is not UNSET:
            field_dict["is_cost_for_master"] = is_cost_for_master
        if enter_hours is not UNSET:
            field_dict["enter_hours"] = enter_hours
        if fee_calculation_method is not UNSET:
            field_dict["fee_calculation_method"] = fee_calculation_method
        if fee_calculation_method_display is not UNSET:
            field_dict["fee_calculation_method_display"] = fee_calculation_method_display
        if progress_calculation_method is not UNSET:
            field_dict["progress_calculation_method"] = progress_calculation_method
        if progress_calculation_method_display is not UNSET:
            field_dict["progress_calculation_method_display"] = progress_calculation_method_display
        if is_advance is not UNSET:
            field_dict["is_advance"] = is_advance
        if budget_used is not UNSET:
            field_dict["budget_used"] = budget_used

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.phase_month import PhaseMonth
        from ..models.project_user_phase import ProjectUserPhase
        from ..models.role_phase import RolePhase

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

        def _parse_dependency_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dependency_display = _parse_dependency_display(d.pop("dependency_display", UNSET))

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

        def _parse_name_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_display = _parse_name_display(d.pop("name_display", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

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

        def _parse_pct_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pct_total = _parse_pct_total(d.pop("pct_total", UNSET))

        def _parse_mockup_pct_total(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mockup_pct_total = _parse_mockup_pct_total(d.pop("mockup_pct_total", UNSET))

        def _parse_pct_total_all_years(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pct_total_all_years = _parse_pct_total_all_years(d.pop("pct_total_all_years", UNSET))

        def _parse_mockup_pct_total_all_years(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mockup_pct_total_all_years = _parse_mockup_pct_total_all_years(
            d.pop("mockup_pct_total_all_years", UNSET)
        )

        def _parse_is_planned(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_planned = _parse_is_planned(d.pop("is_planned", UNSET))

        def _parse_is_assigned(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        is_assigned = _parse_is_assigned(d.pop("is_assigned", UNSET))

        def _parse_in_budget(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        in_budget = _parse_in_budget(d.pop("in_budget", UNSET))

        def _parse_is_valid_planning(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_valid_planning = _parse_is_valid_planning(d.pop("is_valid_planning", UNSET))

        def _parse_is_valid_projection(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_valid_projection = _parse_is_valid_projection(d.pop("is_valid_projection", UNSET))

        def _parse_months_aligned_with_planning_dates(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        months_aligned_with_planning_dates = _parse_months_aligned_with_planning_dates(
            d.pop("months_aligned_with_planning_dates", UNSET)
        )

        def _parse_has_alert(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        has_alert = _parse_has_alert(d.pop("has_alert", UNSET))

        def _parse_is_immediate(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_immediate = _parse_is_immediate(d.pop("is_immediate", UNSET))

        def _parse_jan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        jan = _parse_jan(d.pop("jan", UNSET))

        def _parse_feb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        feb = _parse_feb(d.pop("feb", UNSET))

        def _parse_mar(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mar = _parse_mar(d.pop("mar", UNSET))

        def _parse_apr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        apr = _parse_apr(d.pop("apr", UNSET))

        def _parse_may(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        may = _parse_may(d.pop("may", UNSET))

        def _parse_jun(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        jun = _parse_jun(d.pop("jun", UNSET))

        def _parse_jul(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        jul = _parse_jul(d.pop("jul", UNSET))

        def _parse_aug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aug = _parse_aug(d.pop("aug", UNSET))

        def _parse_sep(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sep = _parse_sep(d.pop("sep", UNSET))

        def _parse_oct_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        oct_ = _parse_oct_(d.pop("oct", UNSET))

        def _parse_nov(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        nov = _parse_nov(d.pop("nov", UNSET))

        def _parse_dec(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dec = _parse_dec(d.pop("dec", UNSET))

        def _parse_months(data: object) -> list[None | PhaseMonth] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                months_type_0 = []
                _months_type_0 = data
                for months_type_0_item_data in _months_type_0:

                    def _parse_months_type_0_item(data: object) -> None | PhaseMonth:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            months_type_0_item_type_1 = PhaseMonth.from_dict(data)

                            return months_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | PhaseMonth, data)

                    months_type_0_item = _parse_months_type_0_item(months_type_0_item_data)

                    months_type_0.append(months_type_0_item)

                return months_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | PhaseMonth] | None | Unset, data)

        months = _parse_months(d.pop("months", UNSET))

        def _parse_user_relations(data: object) -> list[None | ProjectUserPhase] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                user_relations_type_0 = []
                _user_relations_type_0 = data
                for user_relations_type_0_item_data in _user_relations_type_0:

                    def _parse_user_relations_type_0_item(data: object) -> None | ProjectUserPhase:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            user_relations_type_0_item_type_1 = ProjectUserPhase.from_dict(data)

                            return user_relations_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | ProjectUserPhase, data)

                    user_relations_type_0_item = _parse_user_relations_type_0_item(
                        user_relations_type_0_item_data
                    )

                    user_relations_type_0.append(user_relations_type_0_item)

                return user_relations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | ProjectUserPhase] | None | Unset, data)

        user_relations = _parse_user_relations(d.pop("user_relations", UNSET))

        def _parse_role_relations(data: object) -> list[None | RolePhase] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                role_relations_type_0 = []
                _role_relations_type_0 = data
                for role_relations_type_0_item_data in _role_relations_type_0:

                    def _parse_role_relations_type_0_item(data: object) -> None | RolePhase:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            role_relations_type_0_item_type_1 = RolePhase.from_dict(data)

                            return role_relations_type_0_item_type_1
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | RolePhase, data)

                    role_relations_type_0_item = _parse_role_relations_type_0_item(
                        role_relations_type_0_item_data
                    )

                    role_relations_type_0.append(role_relations_type_0_item)

                return role_relations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | RolePhase] | None | Unset, data)

        role_relations = _parse_role_relations(d.pop("role_relations", UNSET))

        def _parse_mockup_assignment_is_planned(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mockup_assignment_is_planned = _parse_mockup_assignment_is_planned(
            d.pop("mockup_assignment_is_planned", UNSET)
        )

        def _parse_project_assignment_is_planned(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_assignment_is_planned = _parse_project_assignment_is_planned(
            d.pop("project_assignment_is_planned", UNSET)
        )

        def _parse_mockup_production_is_planned(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mockup_production_is_planned = _parse_mockup_production_is_planned(
            d.pop("mockup_production_is_planned", UNSET)
        )

        def _parse_project_production_is_planned(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_production_is_planned = _parse_project_production_is_planned(
            d.pop("project_production_is_planned", UNSET)
        )

        def _parse_advanced_planning_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        advanced_planning_enabled = _parse_advanced_planning_enabled(
            d.pop("advanced_planning_enabled", UNSET)
        )

        def _parse_in_timeline(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        in_timeline = _parse_in_timeline(d.pop("in_timeline", UNSET))

        def _parse_shortname(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shortname = _parse_shortname(d.pop("shortname", UNSET))

        _forecast_type = d.pop("forecast_type", UNSET)
        forecast_type: ProjectPhaseProjectionsOutputForecastType | Unset
        if isinstance(_forecast_type, Unset):
            forecast_type = UNSET
        else:
            forecast_type = ProjectPhaseProjectionsOutputForecastType(_forecast_type)

        def _parse_forecast_type_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        forecast_type_display = _parse_forecast_type_display(d.pop("forecast_type_display", UNSET))

        def _parse_forecast_ruleset(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        forecast_ruleset = _parse_forecast_ruleset(d.pop("forecast_ruleset", UNSET))

        def _parse_planning_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        planning_notes = _parse_planning_notes(d.pop("planning_notes", UNSET))

        def _parse_tax_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("tax_rate", UNSET))

        def _parse_master(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        master = _parse_master(d.pop("master", UNSET))

        def _parse_master_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        master_display = _parse_master_display(d.pop("master_display", UNSET))

        def _parse_independent_progress(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        independent_progress = _parse_independent_progress(d.pop("independent_progress", UNSET))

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

        def _parse_is_cost_for_master(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_cost_for_master = _parse_is_cost_for_master(d.pop("is_cost_for_master", UNSET))

        def _parse_enter_hours(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enter_hours = _parse_enter_hours(d.pop("enter_hours", UNSET))

        _fee_calculation_method = d.pop("fee_calculation_method", UNSET)
        fee_calculation_method: ProjectPhaseProjectionsOutputFeeCalculationMethod | Unset
        if isinstance(_fee_calculation_method, Unset):
            fee_calculation_method = UNSET
        else:
            fee_calculation_method = ProjectPhaseProjectionsOutputFeeCalculationMethod(
                _fee_calculation_method
            )

        def _parse_fee_calculation_method_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fee_calculation_method_display = _parse_fee_calculation_method_display(
            d.pop("fee_calculation_method_display", UNSET)
        )

        _progress_calculation_method = d.pop("progress_calculation_method", UNSET)
        progress_calculation_method: ProjectPhaseProjectionsOutputProgressCalculationMethod | Unset
        if isinstance(_progress_calculation_method, Unset):
            progress_calculation_method = UNSET
        else:
            progress_calculation_method = ProjectPhaseProjectionsOutputProgressCalculationMethod(
                _progress_calculation_method
            )

        def _parse_progress_calculation_method_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        progress_calculation_method_display = _parse_progress_calculation_method_display(
            d.pop("progress_calculation_method_display", UNSET)
        )

        def _parse_is_advance(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_advance = _parse_is_advance(d.pop("is_advance", UNSET))

        def _parse_budget_used(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        budget_used = _parse_budget_used(d.pop("budget_used", UNSET))

        project_phase_projections_output = cls(
            id=id,
            api_url=api_url,
            dependency_display=dependency_display,
            dependants=dependants,
            name_display=name_display,
            name=name,
            order=order,
            start_date=start_date,
            end_date=end_date,
            start_date_initial=start_date_initial,
            end_date_initial=end_date_initial,
            start_date_mockup=start_date_mockup,
            end_date_mockup=end_date_mockup,
            start_date_mockup_initial=start_date_mockup_initial,
            end_date_mockup_initial=end_date_mockup_initial,
            pct_total=pct_total,
            mockup_pct_total=mockup_pct_total,
            pct_total_all_years=pct_total_all_years,
            mockup_pct_total_all_years=mockup_pct_total_all_years,
            is_planned=is_planned,
            is_assigned=is_assigned,
            in_budget=in_budget,
            is_valid_planning=is_valid_planning,
            is_valid_projection=is_valid_projection,
            months_aligned_with_planning_dates=months_aligned_with_planning_dates,
            has_alert=has_alert,
            is_immediate=is_immediate,
            jan=jan,
            feb=feb,
            mar=mar,
            apr=apr,
            may=may,
            jun=jun,
            jul=jul,
            aug=aug,
            sep=sep,
            oct_=oct_,
            nov=nov,
            dec=dec,
            months=months,
            user_relations=user_relations,
            role_relations=role_relations,
            mockup_assignment_is_planned=mockup_assignment_is_planned,
            project_assignment_is_planned=project_assignment_is_planned,
            mockup_production_is_planned=mockup_production_is_planned,
            project_production_is_planned=project_production_is_planned,
            advanced_planning_enabled=advanced_planning_enabled,
            in_timeline=in_timeline,
            shortname=shortname,
            forecast_type=forecast_type,
            forecast_type_display=forecast_type_display,
            forecast_ruleset=forecast_ruleset,
            planning_notes=planning_notes,
            tax_rate=tax_rate,
            master=master,
            master_display=master_display,
            independent_progress=independent_progress,
            independent_dates=independent_dates,
            independent_info=independent_info,
            is_cost_for_master=is_cost_for_master,
            enter_hours=enter_hours,
            fee_calculation_method=fee_calculation_method,
            fee_calculation_method_display=fee_calculation_method_display,
            progress_calculation_method=progress_calculation_method,
            progress_calculation_method_display=progress_calculation_method_display,
            is_advance=is_advance,
            budget_used=budget_used,
        )

        project_phase_projections_output.additional_properties = d
        return project_phase_projections_output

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
