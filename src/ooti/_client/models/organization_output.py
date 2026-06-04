from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.organization_output_accounting_period import OrganizationOutputAccountingPeriod
from ..models.organization_output_billable_calculation import OrganizationOutputBillableCalculation
from ..models.organization_output_billing_method import OrganizationOutputBillingMethod
from ..models.organization_output_country import OrganizationOutputCountry
from ..models.organization_output_default_week_start_day import (
    OrganizationOutputDefaultWeekStartDay,
)
from ..models.organization_output_fixed_cost_method import OrganizationOutputFixedCostMethod
from ..models.organization_output_interval import OrganizationOutputInterval
from ..models.organization_output_invoice_order_by import OrganizationOutputInvoiceOrderBy
from ..models.organization_output_invoice_separator import OrganizationOutputInvoiceSeparator
from ..models.organization_output_org_size_type_1 import OrganizationOutputOrgSizeType1
from ..models.organization_output_org_size_type_2_type_1 import OrganizationOutputOrgSizeType2Type1
from ..models.organization_output_org_size_type_3_type_1 import OrganizationOutputOrgSizeType3Type1
from ..models.organization_output_org_types_type_0_item import OrganizationOutputOrgTypesType0Item
from ..models.organization_output_plan import OrganizationOutputPlan
from ..models.organization_output_project_ordering_type_1 import (
    OrganizationOutputProjectOrderingType1,
)
from ..models.organization_output_project_ordering_type_2_type_1 import (
    OrganizationOutputProjectOrderingType2Type1,
)
from ..models.organization_output_project_ordering_type_3_type_1 import (
    OrganizationOutputProjectOrderingType3Type1,
)
from ..models.organization_output_project_projected_internal_costs_method import (
    OrganizationOutputProjectProjectedInternalCostsMethod,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationOutput")


@_attrs_define
class OrganizationOutput:
    """
    Attributes:
        absolute_url (None | str | Unset):
        country (OrganizationOutputCountry | Unset): * `AF` - Afghanistan
            * `ZA` - Afrique du Sud
            * `AL` - Albanie
            * `DZ` - Algérie
            * `DE` - Allemagne
            * `AD` - Andorre
            * `AO` - Angola
            * `AI` - Anguilla
            * `AQ` - Antarctique
            * `AG` - Antigua-et-Barbuda
            * `SA` - Arabie Saoudite
            * `AR` - Argentine
            * `AM` - Arménie
            * `AW` - Aruba
            * `AU` - Australie
            * `AT` - Autriche
            * `AZ` - Azerbaïdjan
            * `BS` - Bahamas
            * `BH` - Bahreïn
            * `BD` - Bangladesh
            * `BB` - Barbade
            * `BE` - Belgique
            * `BZ` - Bélize
            * `BJ` - Bénin
            * `BM` - Bermudes
            * `BT` - Bhoutan
            * `BY` - Biélorussie
            * `MM` - Birmanie
            * `BO` - Bolivie
            * `BQ` - Bonaire, Saint Eustache et Saba
            * `BA` - Bosnie-Herzégovine
            * `BW` - Botswana
            * `BR` - Brésil
            * `BN` - Brunei
            * `BG` - Bulgarie
            * `BF` - Burkina Faso
            * `BI` - Burundi
            * `KH` - Cambodge
            * `CM` - Cameroun
            * `CA` - Canada
            * `CV` - Cap-Vert
            * `CL` - Chili
            * `CN` - Chine
            * `CY` - Chypre
            * `CO` - Colombie
            * `KM` - Comores
            * `CG` - Congo
            * `KP` - Corée du Nord
            * `KR` - Corée du Sud
            * `CR` - Costa Rica
            * `CI` - Côte d'Ivoire
            * `HR` - Croatie
            * `CU` - Cuba
            * `CW` - Curaçao
            * `DK` - Danemark
            * `DJ` - Djibouti
            * `DM` - Dominique
            * `EG` - Égypte
            * `AE` - Émirats arabes unis
            * `EC` - Équateur
            * `ER` - Érythrée
            * `ES` - Espagne
            * `EE` - Estonie
            * `SZ` - Eswatini (République d')
            * `US` - États-Unis d'Amérique
            * `ET` - Éthiopie
            * `FJ` - Fidji
            * `FI` - Finlande
            * `FR` - France
            * `GA` - Gabon
            * `GM` - Gambie
            * `GE` - Géorgie
            * `GS` - Géorgie du Sud-et-les Îles Sandwich du Sud
            * `GH` - Ghana
            * `GI` - Gibraltar
            * `GR` - Grèce
            * `GD` - Grenade
            * `GL` - Groenland
            * `GP` - Guadeloupe
            * `GU` - Guam
            * `GT` - Guatémala
            * `GG` - Guernesey
            * `GN` - Guinée
            * `GQ` - Guinée équatoriale
            * `GW` - Guinée-Bissau
            * `GY` - Guyane
            * `GF` - Guyane française
            * `HT` - Haïti
            * `HN` - Honduras
            * `HK` - Hong Kong
            * `HU` - Hongrie
            * `BV` - Île Bouvet
            * `CX` - Île Christmas
            * `SJ` - Île Jan Mayen
            * `NF` - Île Norfolk
            * `PN` - Île Pitcairn
            * `IM` - Île de Man
            * `AX` - Îles Åland
            * `KY` - Îles Caïmans
            * `CC` - Îles Cocos
            * `CK` - Îles Cook
            * `FO` - Îles Féroé
            * `HM` - Îles Heard-et-MacDonald
            * `FK` - Îles Malouines
            * `MP` - Îles Mariannes du Nord
            * `MH` - Îles Marshal
            * `TC` - Îles Turques-et-Caïques
            * `VG` - Îles Vierges britanniques
            * `VI` - Îles Vierges des États-Unis
            * `UM` - Îles mineures éloignées des États-Unis
            * `IN` - Inde
            * `ID` - Indonésie
            * `IQ` - Irak
            * `IR` - Iran
            * `IE` - Irlande
            * `IS` - Islande
            * `IL` - Israël
            * `IT` - Italie
            * `JM` - Jamaïque
            * `JP` - Japon
            * `JE` - Jersey
            * `JO` - Jordanie
            * `KZ` - Kazakhstan
            * `KE` - Kenya
            * `KG` - Kirghizistan
            * `KI` - Kiribati
            * `KW` - Koweït
            * `LA` - Laos
            * `LS` - Lesotho
            * `LV` - Lettonie
            * `LB` - Liban
            * `LR` - Libéria
            * `LY` - Libye
            * `LI` - Liechtenstein
            * `LT` - Lituanie
            * `LU` - Luxembourg
            * `MO` - Macao
            * `MG` - Madagascar
            * `MY` - Malaisie
            * `MW` - Malawi
            * `MV` - Maldives
            * `ML` - Mali
            * `MT` - Malte
            * `MA` - Maroc
            * `MQ` - Martinique
            * `MU` - Maurice
            * `MR` - Mauritanie
            * `YT` - Mayotte
            * `MX` - Mexique
            * `FM` - Micronésie (États Fédérés de)
            * `MD` - Moldavie
            * `MC` - Monaco
            * `MN` - Mongolie
            * `ME` - Monténégro
            * `MS` - Montserrat
            * `MZ` - Mozambique
            * `NA` - Namibie
            * `NR` - Nauru
            * `NP` - Népal
            * `NI` - Nicaragua
            * `NE` - Niger
            * `NG` - Nigeria
            * `NU` - Niue
            * `NO` - Norvège
            * `NC` - Nouvelle-Calédonie
            * `NZ` - Nouvelle-Zélande
            * `OM` - Oman
            * `UG` - Ouganda
            * `UZ` - Ouzbékistan
            * `PK` - Pakistan
            * `PW` - Palaos
            * `PS` - Palestine, État de
            * `PA` - Panama
            * `PG` - Papouasie-Nouvelle-Guinée
            * `PY` - Paraguay
            * `NL` - Pays-Bas
            * `PE` - Pérou
            * `PH` - Philippines
            * `PL` - Pologne
            * `PF` - Polynésie française
            * `PR` - Porto Rico
            * `PT` - Portugal
            * `QA` - Qatar
            * `CF` - République centrafricaine
            * `MK` - République de Macédoine du Nord
            * `CD` - République démocratique du Congo
            * `DO` - République dominicaine
            * `CZ` - République tchèque
            * `RE` - Réunion, La
            * `RO` - Roumanie
            * `GB` - Royaume-Uni
            * `RU` - Russie
            * `RW` - Rwanda
            * `EH` - Sahara occidental
            * `BL` - Saint Barthélemy
            * `KN` - Saint-Christophe-et-Niévès
            * `SM` - Saint-Marin
            * `MF` - Saint-Martin (Antilles françaises)
            * `SX` - Saint-Martin (Royaume des Pays-Bas)
            * `PM` - Saint-Pierre-et-Miquelon
            * `VA` - Saint-Siège
            * `VC` - Saint-Vincent-et-les-Grenadines
            * `SH` - Sainte-Hélène, Ascension et Tristan da Cunha
            * `LC` - Sainte-Lucie
            * `SB` - Salomon
            * `SV` - Salvador
            * `WS` - Samoa
            * `AS` - Samoa américaines
            * `ST` - Sao Tomé-et-Principe
            * `SN` - Sénégal
            * `RS` - Serbie
            * `SC` - Seychelles
            * `SL` - Sierra Leone
            * `SG` - Singapour
            * `SK` - Slovaquie
            * `SI` - Slovénie
            * `SO` - Somalie
            * `SD` - Soudan
            * `SS` - Soudan du Sud
            * `LK` - Sri Lanka
            * `SE` - Suède
            * `CH` - Suisse
            * `SR` - Suriname
            * `SY` - Syrie
            * `TJ` - Tadjikistan
            * `TW` - Taïwan
            * `TZ` - Tanzanie
            * `TD` - Tchad
            * `TF` - Terres australes et antarctiques françaises
            * `IO` - Territoire britannique de l'océan Indien
            * `TH` - Thaïlande
            * `TL` - Timor Oriental
            * `TG` - Togo
            * `TK` - Tokelau
            * `TO` - Tonga
            * `TT` - Trinidad et Tobago
            * `TN` - Tunisie
            * `TM` - Turkménistan
            * `TR` - Turquie
            * `TV` - Tuvalu
            * `UA` - Ukraine
            * `UY` - Uruguay
            * `VU` - Vanuatu
            * `VE` - Venezuela
            * `VN` - Viêt Nam
            * `WF` - Wallis et Futuna
            * `YE` - Yémen
            * `ZM` - Zambie
            * `ZW` - Zimbabwe
        is_user_period_budget_sync_enabled (bool | None | Unset):
        jobs_enabled (bool | None | Unset):
        leads_enabled (bool | None | Unset):
        leads_revenue_enabled (bool | None | Unset):
        logo (None | str | Unset):
        managed_contracts_enabled (bool | None | Unset):
        mandate_fees_enabled (bool | None | Unset):
        margin_focus (bool | None | Unset):
        multi_client_billing_enabled (bool | None | Unset):
        multi_tax_enabled (bool | None | Unset):
        multi_user_hours_logging (bool | None | Unset):
        name (None | str | Unset):
        order_projects_by_code (bool | None | Unset):
        org_size (None | OrganizationOutputOrgSizeType1 | OrganizationOutputOrgSizeType2Type1 |
            OrganizationOutputOrgSizeType3Type1 | Unset): * `1` - 1 collaborateur
            * `2-3` - 2 à 3 collaborateurs
            * `4-15` - 4 à 15 collaborateurs
            * `16-25` - 16 à 25 collaborateurs
            * `26-50` - 26 à 50 collaborateurs
            * `51+` - 51+ collaborateurs
        org_type (None | str | Unset):
        org_types (list[OrganizationOutputOrgTypesType0Item] | None | Unset):
        partial_balance_accumulation_enabled (bool | None | Unset):
        payroll_elements_enabled (bool | None | Unset):
        personnel_enabled (bool | None | Unset):
        pk (int | None | Unset):
        plan (OrganizationOutputPlan | Unset): * `studio_user` - Studio
            * `agency_user` - Agence
            * `enterprise_user` - Entreprise
            * `pro` - Pro
            * `starter` - Starter
            * `premium` - Premium
            * `custom` - Personnalisé
        plan_code_format (None | str | Unset):
        postal_code (None | str | Unset):
        production_revenue_enabled (bool | None | Unset):
        project_ordering (None | OrganizationOutputProjectOrderingType1 | OrganizationOutputProjectOrderingType2Type1 |
            OrganizationOutputProjectOrderingType3Type1 | Unset): * `project_title` - Titre
            * `case_number` - Code
            * `case_number_int` - Numéro du dossier
        project_projected_internal_costs_method (OrganizationOutputProjectProjectedInternalCostsMethod | Unset): *
            `budget` - Budget
            * `resource` - Ressources
        projections_enabled (bool | None | Unset):
        promo_code (None | str | Unset):
        province (None | str | Unset):
        public_indices_enabled (bool | None | Unset):
        recuperation_enabled (bool | None | Unset):
        remote_work_enabled (bool | None | Unset):
        remove_canceled_invoices_from_revenue (bool | None | Unset):
        reports_enabled (bool | None | Unset):
        resource_planning_pct_mode (bool | None | Unset):
        revenue_adjustment_enabled (bool | None | Unset):
        reviews_enabled (bool | None | Unset):
        rtt_enabled (bool | None | Unset):
        show_contractor_ibans (bool | None | Unset):
        show_cost_exports (bool | None | Unset):
        show_project_status (bool | None | Unset):
        slug (None | str | Unset):
        slugify (None | str | Unset):
        smtp_enabled (bool | None | Unset):
        split_recuperation (bool | None | Unset):
        split_rtt (bool | None | Unset):
        subcontractor_contract_item_planning (bool | None | Unset):
        subcontractor_planning_enabled (bool | None | Unset):
        suppliers_enabled (bool | None | Unset):
        task_estimates_enabled (bool | None | Unset):
        tasks_enabled (bool | None | Unset):
        team_level_invoice_increment (bool | None | Unset):
        timeoff_balances_enabled (bool | None | Unset):
        timeoff_drafts_enabled (bool | None | Unset):
        treatment_enabled (bool | None | Unset):
        accounting_exports_enabled (bool | None | Unset):
        accounting_integrations_enabled (bool | None | Unset):
        accounting_period (OrganizationOutputAccountingPeriod | Unset): * `1` - Janv.
            * `2` - Févr.
            * `3` - Mars
            * `4` - Avr.
            * `5` - Mai
            * `6` - Juin
            * `7` - Juil.
            * `8` - Août
            * `9` - Sept.
            * `10` - Oct.
            * `11` - Nov.
            * `12` - Dec.
        address (None | str | Unset):
        all_years_invoice_increment (bool | None | Unset):
        allow_invoice_edit_after_valid (bool | None | Unset):
        annex_revisions_enabled (bool | None | Unset):
        auditlog_enabled (bool | None | Unset):
        availability_analytics_enabled (bool | None | Unset):
        availability_enabled (bool | None | Unset):
        banks (list[int | None] | None | Unset):
        billable_calculation (OrganizationOutputBillableCalculation | Unset): * `progress` - Avancement
            * `planned` - Facturation planifiée
        billing_method (OrganizationOutputBillingMethod | Unset): * `stripe` - Stripe
            * `other` - Autre
        blog_enabled (bool | None | Unset):
        budgets_enabled (bool | None | Unset):
        can_customize_invoice_codes (bool | None | Unset):
        can_manage_vat (bool | None | Unset):
        city (None | str | Unset):
        client_groups_enabled (bool | None | Unset):
        close_weeks_automatically (bool | None | Unset):
        company_code (None | str | Unset):
        contacts_enabled (bool | None | Unset):
        continous_credit_note_code (bool | None | Unset):
        contractor_invoicing_enabled (bool | None | Unset):
        contractors_enabled (bool | None | Unset):
        created_at (datetime.datetime | None | Unset):
        currency (int | None | Unset):
        currency_detail (None | str | Unset):
        custom_fields_enabled (bool | None | Unset):
        custom_fields_limit (int | None | Unset):
        days_invoices_past_due (int | None | Unset):
        deduct_direct_subcontractors (bool | None | Unset):
        deduct_holidays_from_overtime (bool | None | Unset):
        default_vacation_type (int | None | Unset):
        default_week_start_day (OrganizationOutputDefaultWeekStartDay | Unset): * `monday` - Lundi
            * `tuesday` - Mardi
            * `wednesday` - Mercredi
            * `thursday` - Jeudi
            * `friday` - Vendredi
            * `saturday` - Samedi
            * `sunday` - Dimanche
        deliverables_enabled (bool | None | Unset):
        departments_enabled (bool | None | Unset):
        is_consolidated_invoice_items (bool | None | Unset):
        sync_period_progress_with_time_entry (bool | None | Unset):
        sync_project_dates_with_phases (bool | None | Unset):
        discount_future_timeoff_requests (bool | None | Unset):
        display_project_id (bool | None | Unset):
        enable_dynamic_weekly_hours_limit (bool | None | Unset):
        enable_invoice_prior_dating (bool | None | Unset):
        exceptional_timeoff (bool | None | Unset):
        expenses_enabled (bool | None | Unset):
        fees_enabled (bool | None | Unset):
        ffne_enabled (bool | None | Unset):
        files_enabled (bool | None | Unset):
        finance_enabled (bool | None | Unset):
        fixed_cost_month_mode (bool | None | Unset):
        forecast_rules_enabled (bool | None | Unset):
        freelancers_enabled (bool | None | Unset):
        has_support_enabled (None | str | Unset):
        hours_enabled (bool | None | Unset):
        hours_production_enabled (bool | None | Unset):
        insourcing_projections_enabled (bool | None | Unset):
        interval (OrganizationOutputInterval | Unset): * `monthly` - Mensuel
            * `annual` - Annuel
        invoice_email_from (None | str | Unset):
        invoice_email_from_display (None | str | Unset):
        invoice_followups_enabled (bool | None | Unset):
        invoice_increment_start (int | None | Unset):
        quote_increment_start (int | None | Unset):
        invoice_order_by (OrganizationOutputInvoiceOrderBy | Unset): * `year_month_code` - Année Mois Code
            * `invoice_date` - Date d'emission
            * `number` - Numéro
            * `code` - Code
        invoice_sending_enabled (bool | None | Unset):
        invoice_separator (OrganizationOutputInvoiceSeparator | Unset): * `-` - -
            * `/` - /
            * `no_separator` - Aucun séparateur
        invoicing_compliance_enabled (bool | None | Unset):
        invoicing_enabled (bool | None | Unset):
        is_active_subscription (bool | None | Unset):
        is_demo (bool | None | Unset):
        is_trial (bool | None | Unset):
        trial_end (datetime.date | None | Unset):
        trips_enabled (bool | None | Unset):
        use_calculated_overtime (bool | None | Unset):
        use_timelog_increments (bool | None | Unset):
        use_weekly_overtime (bool | None | Unset):
        validate_weeks_automatically (bool | None | Unset):
        validate_weeks_automatically_days_nb (int | None | Unset):
        validation_enabled (bool | None | Unset):
        view_as_permissions_enabled (bool | None | Unset):
        week_structure_configs_enabled (bool | None | Unset):
        with_unallocated_payroll (bool | None | Unset):
        fixed_cost_method (OrganizationOutputFixedCostMethod | Unset): * `payroll` - Salaires
            * `time` - Temps
        use_worklogs_for_payroll_cost (bool | None | Unset):
        individualized_vat (bool | None | Unset):
        has_chat_enabled (None | str | Unset):
        chargebee_customer_id (None | str | Unset):
        team_limit (int | None | Unset):
        user_limit (int | None | Unset):
        can_add_users (None | str | Unset):
        seats_used (None | str | Unset):
    """

    absolute_url: None | str | Unset = UNSET
    country: OrganizationOutputCountry | Unset = UNSET
    is_user_period_budget_sync_enabled: bool | None | Unset = UNSET
    jobs_enabled: bool | None | Unset = UNSET
    leads_enabled: bool | None | Unset = UNSET
    leads_revenue_enabled: bool | None | Unset = UNSET
    logo: None | str | Unset = UNSET
    managed_contracts_enabled: bool | None | Unset = UNSET
    mandate_fees_enabled: bool | None | Unset = UNSET
    margin_focus: bool | None | Unset = UNSET
    multi_client_billing_enabled: bool | None | Unset = UNSET
    multi_tax_enabled: bool | None | Unset = UNSET
    multi_user_hours_logging: bool | None | Unset = UNSET
    name: None | str | Unset = UNSET
    order_projects_by_code: bool | None | Unset = UNSET
    org_size: (
        None
        | OrganizationOutputOrgSizeType1
        | OrganizationOutputOrgSizeType2Type1
        | OrganizationOutputOrgSizeType3Type1
        | Unset
    ) = UNSET
    org_type: None | str | Unset = UNSET
    org_types: list[OrganizationOutputOrgTypesType0Item] | None | Unset = UNSET
    partial_balance_accumulation_enabled: bool | None | Unset = UNSET
    payroll_elements_enabled: bool | None | Unset = UNSET
    personnel_enabled: bool | None | Unset = UNSET
    pk: int | None | Unset = UNSET
    plan: OrganizationOutputPlan | Unset = UNSET
    plan_code_format: None | str | Unset = UNSET
    postal_code: None | str | Unset = UNSET
    production_revenue_enabled: bool | None | Unset = UNSET
    project_ordering: (
        None
        | OrganizationOutputProjectOrderingType1
        | OrganizationOutputProjectOrderingType2Type1
        | OrganizationOutputProjectOrderingType3Type1
        | Unset
    ) = UNSET
    project_projected_internal_costs_method: (
        OrganizationOutputProjectProjectedInternalCostsMethod | Unset
    ) = UNSET
    projections_enabled: bool | None | Unset = UNSET
    promo_code: None | str | Unset = UNSET
    province: None | str | Unset = UNSET
    public_indices_enabled: bool | None | Unset = UNSET
    recuperation_enabled: bool | None | Unset = UNSET
    remote_work_enabled: bool | None | Unset = UNSET
    remove_canceled_invoices_from_revenue: bool | None | Unset = UNSET
    reports_enabled: bool | None | Unset = UNSET
    resource_planning_pct_mode: bool | None | Unset = UNSET
    revenue_adjustment_enabled: bool | None | Unset = UNSET
    reviews_enabled: bool | None | Unset = UNSET
    rtt_enabled: bool | None | Unset = UNSET
    show_contractor_ibans: bool | None | Unset = UNSET
    show_cost_exports: bool | None | Unset = UNSET
    show_project_status: bool | None | Unset = UNSET
    slug: None | str | Unset = UNSET
    slugify: None | str | Unset = UNSET
    smtp_enabled: bool | None | Unset = UNSET
    split_recuperation: bool | None | Unset = UNSET
    split_rtt: bool | None | Unset = UNSET
    subcontractor_contract_item_planning: bool | None | Unset = UNSET
    subcontractor_planning_enabled: bool | None | Unset = UNSET
    suppliers_enabled: bool | None | Unset = UNSET
    task_estimates_enabled: bool | None | Unset = UNSET
    tasks_enabled: bool | None | Unset = UNSET
    team_level_invoice_increment: bool | None | Unset = UNSET
    timeoff_balances_enabled: bool | None | Unset = UNSET
    timeoff_drafts_enabled: bool | None | Unset = UNSET
    treatment_enabled: bool | None | Unset = UNSET
    accounting_exports_enabled: bool | None | Unset = UNSET
    accounting_integrations_enabled: bool | None | Unset = UNSET
    accounting_period: OrganizationOutputAccountingPeriod | Unset = UNSET
    address: None | str | Unset = UNSET
    all_years_invoice_increment: bool | None | Unset = UNSET
    allow_invoice_edit_after_valid: bool | None | Unset = UNSET
    annex_revisions_enabled: bool | None | Unset = UNSET
    auditlog_enabled: bool | None | Unset = UNSET
    availability_analytics_enabled: bool | None | Unset = UNSET
    availability_enabled: bool | None | Unset = UNSET
    banks: list[int | None] | None | Unset = UNSET
    billable_calculation: OrganizationOutputBillableCalculation | Unset = UNSET
    billing_method: OrganizationOutputBillingMethod | Unset = UNSET
    blog_enabled: bool | None | Unset = UNSET
    budgets_enabled: bool | None | Unset = UNSET
    can_customize_invoice_codes: bool | None | Unset = UNSET
    can_manage_vat: bool | None | Unset = UNSET
    city: None | str | Unset = UNSET
    client_groups_enabled: bool | None | Unset = UNSET
    close_weeks_automatically: bool | None | Unset = UNSET
    company_code: None | str | Unset = UNSET
    contacts_enabled: bool | None | Unset = UNSET
    continous_credit_note_code: bool | None | Unset = UNSET
    contractor_invoicing_enabled: bool | None | Unset = UNSET
    contractors_enabled: bool | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    currency: int | None | Unset = UNSET
    currency_detail: None | str | Unset = UNSET
    custom_fields_enabled: bool | None | Unset = UNSET
    custom_fields_limit: int | None | Unset = UNSET
    days_invoices_past_due: int | None | Unset = UNSET
    deduct_direct_subcontractors: bool | None | Unset = UNSET
    deduct_holidays_from_overtime: bool | None | Unset = UNSET
    default_vacation_type: int | None | Unset = UNSET
    default_week_start_day: OrganizationOutputDefaultWeekStartDay | Unset = UNSET
    deliverables_enabled: bool | None | Unset = UNSET
    departments_enabled: bool | None | Unset = UNSET
    is_consolidated_invoice_items: bool | None | Unset = UNSET
    sync_period_progress_with_time_entry: bool | None | Unset = UNSET
    sync_project_dates_with_phases: bool | None | Unset = UNSET
    discount_future_timeoff_requests: bool | None | Unset = UNSET
    display_project_id: bool | None | Unset = UNSET
    enable_dynamic_weekly_hours_limit: bool | None | Unset = UNSET
    enable_invoice_prior_dating: bool | None | Unset = UNSET
    exceptional_timeoff: bool | None | Unset = UNSET
    expenses_enabled: bool | None | Unset = UNSET
    fees_enabled: bool | None | Unset = UNSET
    ffne_enabled: bool | None | Unset = UNSET
    files_enabled: bool | None | Unset = UNSET
    finance_enabled: bool | None | Unset = UNSET
    fixed_cost_month_mode: bool | None | Unset = UNSET
    forecast_rules_enabled: bool | None | Unset = UNSET
    freelancers_enabled: bool | None | Unset = UNSET
    has_support_enabled: None | str | Unset = UNSET
    hours_enabled: bool | None | Unset = UNSET
    hours_production_enabled: bool | None | Unset = UNSET
    insourcing_projections_enabled: bool | None | Unset = UNSET
    interval: OrganizationOutputInterval | Unset = UNSET
    invoice_email_from: None | str | Unset = UNSET
    invoice_email_from_display: None | str | Unset = UNSET
    invoice_followups_enabled: bool | None | Unset = UNSET
    invoice_increment_start: int | None | Unset = UNSET
    quote_increment_start: int | None | Unset = UNSET
    invoice_order_by: OrganizationOutputInvoiceOrderBy | Unset = UNSET
    invoice_sending_enabled: bool | None | Unset = UNSET
    invoice_separator: OrganizationOutputInvoiceSeparator | Unset = UNSET
    invoicing_compliance_enabled: bool | None | Unset = UNSET
    invoicing_enabled: bool | None | Unset = UNSET
    is_active_subscription: bool | None | Unset = UNSET
    is_demo: bool | None | Unset = UNSET
    is_trial: bool | None | Unset = UNSET
    trial_end: datetime.date | None | Unset = UNSET
    trips_enabled: bool | None | Unset = UNSET
    use_calculated_overtime: bool | None | Unset = UNSET
    use_timelog_increments: bool | None | Unset = UNSET
    use_weekly_overtime: bool | None | Unset = UNSET
    validate_weeks_automatically: bool | None | Unset = UNSET
    validate_weeks_automatically_days_nb: int | None | Unset = UNSET
    validation_enabled: bool | None | Unset = UNSET
    view_as_permissions_enabled: bool | None | Unset = UNSET
    week_structure_configs_enabled: bool | None | Unset = UNSET
    with_unallocated_payroll: bool | None | Unset = UNSET
    fixed_cost_method: OrganizationOutputFixedCostMethod | Unset = UNSET
    use_worklogs_for_payroll_cost: bool | None | Unset = UNSET
    individualized_vat: bool | None | Unset = UNSET
    has_chat_enabled: None | str | Unset = UNSET
    chargebee_customer_id: None | str | Unset = UNSET
    team_limit: int | None | Unset = UNSET
    user_limit: int | None | Unset = UNSET
    can_add_users: None | str | Unset = UNSET
    seats_used: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        absolute_url: None | str | Unset
        if isinstance(self.absolute_url, Unset):
            absolute_url = UNSET
        else:
            absolute_url = self.absolute_url

        country: str | Unset = UNSET
        if not isinstance(self.country, Unset):
            country = self.country.value

        is_user_period_budget_sync_enabled: bool | None | Unset
        if isinstance(self.is_user_period_budget_sync_enabled, Unset):
            is_user_period_budget_sync_enabled = UNSET
        else:
            is_user_period_budget_sync_enabled = self.is_user_period_budget_sync_enabled

        jobs_enabled: bool | None | Unset
        if isinstance(self.jobs_enabled, Unset):
            jobs_enabled = UNSET
        else:
            jobs_enabled = self.jobs_enabled

        leads_enabled: bool | None | Unset
        if isinstance(self.leads_enabled, Unset):
            leads_enabled = UNSET
        else:
            leads_enabled = self.leads_enabled

        leads_revenue_enabled: bool | None | Unset
        if isinstance(self.leads_revenue_enabled, Unset):
            leads_revenue_enabled = UNSET
        else:
            leads_revenue_enabled = self.leads_revenue_enabled

        logo: None | str | Unset
        if isinstance(self.logo, Unset):
            logo = UNSET
        else:
            logo = self.logo

        managed_contracts_enabled: bool | None | Unset
        if isinstance(self.managed_contracts_enabled, Unset):
            managed_contracts_enabled = UNSET
        else:
            managed_contracts_enabled = self.managed_contracts_enabled

        mandate_fees_enabled: bool | None | Unset
        if isinstance(self.mandate_fees_enabled, Unset):
            mandate_fees_enabled = UNSET
        else:
            mandate_fees_enabled = self.mandate_fees_enabled

        margin_focus: bool | None | Unset
        if isinstance(self.margin_focus, Unset):
            margin_focus = UNSET
        else:
            margin_focus = self.margin_focus

        multi_client_billing_enabled: bool | None | Unset
        if isinstance(self.multi_client_billing_enabled, Unset):
            multi_client_billing_enabled = UNSET
        else:
            multi_client_billing_enabled = self.multi_client_billing_enabled

        multi_tax_enabled: bool | None | Unset
        if isinstance(self.multi_tax_enabled, Unset):
            multi_tax_enabled = UNSET
        else:
            multi_tax_enabled = self.multi_tax_enabled

        multi_user_hours_logging: bool | None | Unset
        if isinstance(self.multi_user_hours_logging, Unset):
            multi_user_hours_logging = UNSET
        else:
            multi_user_hours_logging = self.multi_user_hours_logging

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        order_projects_by_code: bool | None | Unset
        if isinstance(self.order_projects_by_code, Unset):
            order_projects_by_code = UNSET
        else:
            order_projects_by_code = self.order_projects_by_code

        org_size: None | str | Unset
        if isinstance(self.org_size, Unset):
            org_size = UNSET
        elif (
            isinstance(self.org_size, OrganizationOutputOrgSizeType1)
            or isinstance(self.org_size, OrganizationOutputOrgSizeType2Type1)
            or isinstance(self.org_size, OrganizationOutputOrgSizeType3Type1)
        ):
            org_size = self.org_size.value
        else:
            org_size = self.org_size

        org_type: None | str | Unset
        if isinstance(self.org_type, Unset):
            org_type = UNSET
        else:
            org_type = self.org_type

        org_types: list[str] | None | Unset
        if isinstance(self.org_types, Unset):
            org_types = UNSET
        elif isinstance(self.org_types, list):
            org_types = []
            for org_types_type_0_item_data in self.org_types:
                org_types_type_0_item = org_types_type_0_item_data.value
                org_types.append(org_types_type_0_item)

        else:
            org_types = self.org_types

        partial_balance_accumulation_enabled: bool | None | Unset
        if isinstance(self.partial_balance_accumulation_enabled, Unset):
            partial_balance_accumulation_enabled = UNSET
        else:
            partial_balance_accumulation_enabled = self.partial_balance_accumulation_enabled

        payroll_elements_enabled: bool | None | Unset
        if isinstance(self.payroll_elements_enabled, Unset):
            payroll_elements_enabled = UNSET
        else:
            payroll_elements_enabled = self.payroll_elements_enabled

        personnel_enabled: bool | None | Unset
        if isinstance(self.personnel_enabled, Unset):
            personnel_enabled = UNSET
        else:
            personnel_enabled = self.personnel_enabled

        pk: int | None | Unset
        if isinstance(self.pk, Unset):
            pk = UNSET
        else:
            pk = self.pk

        plan: str | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan.value

        plan_code_format: None | str | Unset
        if isinstance(self.plan_code_format, Unset):
            plan_code_format = UNSET
        else:
            plan_code_format = self.plan_code_format

        postal_code: None | str | Unset
        if isinstance(self.postal_code, Unset):
            postal_code = UNSET
        else:
            postal_code = self.postal_code

        production_revenue_enabled: bool | None | Unset
        if isinstance(self.production_revenue_enabled, Unset):
            production_revenue_enabled = UNSET
        else:
            production_revenue_enabled = self.production_revenue_enabled

        project_ordering: None | str | Unset
        if isinstance(self.project_ordering, Unset):
            project_ordering = UNSET
        elif (
            isinstance(self.project_ordering, OrganizationOutputProjectOrderingType1)
            or isinstance(self.project_ordering, OrganizationOutputProjectOrderingType2Type1)
            or isinstance(self.project_ordering, OrganizationOutputProjectOrderingType3Type1)
        ):
            project_ordering = self.project_ordering.value
        else:
            project_ordering = self.project_ordering

        project_projected_internal_costs_method: str | Unset = UNSET
        if not isinstance(self.project_projected_internal_costs_method, Unset):
            project_projected_internal_costs_method = (
                self.project_projected_internal_costs_method.value
            )

        projections_enabled: bool | None | Unset
        if isinstance(self.projections_enabled, Unset):
            projections_enabled = UNSET
        else:
            projections_enabled = self.projections_enabled

        promo_code: None | str | Unset
        if isinstance(self.promo_code, Unset):
            promo_code = UNSET
        else:
            promo_code = self.promo_code

        province: None | str | Unset
        if isinstance(self.province, Unset):
            province = UNSET
        else:
            province = self.province

        public_indices_enabled: bool | None | Unset
        if isinstance(self.public_indices_enabled, Unset):
            public_indices_enabled = UNSET
        else:
            public_indices_enabled = self.public_indices_enabled

        recuperation_enabled: bool | None | Unset
        if isinstance(self.recuperation_enabled, Unset):
            recuperation_enabled = UNSET
        else:
            recuperation_enabled = self.recuperation_enabled

        remote_work_enabled: bool | None | Unset
        if isinstance(self.remote_work_enabled, Unset):
            remote_work_enabled = UNSET
        else:
            remote_work_enabled = self.remote_work_enabled

        remove_canceled_invoices_from_revenue: bool | None | Unset
        if isinstance(self.remove_canceled_invoices_from_revenue, Unset):
            remove_canceled_invoices_from_revenue = UNSET
        else:
            remove_canceled_invoices_from_revenue = self.remove_canceled_invoices_from_revenue

        reports_enabled: bool | None | Unset
        if isinstance(self.reports_enabled, Unset):
            reports_enabled = UNSET
        else:
            reports_enabled = self.reports_enabled

        resource_planning_pct_mode: bool | None | Unset
        if isinstance(self.resource_planning_pct_mode, Unset):
            resource_planning_pct_mode = UNSET
        else:
            resource_planning_pct_mode = self.resource_planning_pct_mode

        revenue_adjustment_enabled: bool | None | Unset
        if isinstance(self.revenue_adjustment_enabled, Unset):
            revenue_adjustment_enabled = UNSET
        else:
            revenue_adjustment_enabled = self.revenue_adjustment_enabled

        reviews_enabled: bool | None | Unset
        if isinstance(self.reviews_enabled, Unset):
            reviews_enabled = UNSET
        else:
            reviews_enabled = self.reviews_enabled

        rtt_enabled: bool | None | Unset
        if isinstance(self.rtt_enabled, Unset):
            rtt_enabled = UNSET
        else:
            rtt_enabled = self.rtt_enabled

        show_contractor_ibans: bool | None | Unset
        if isinstance(self.show_contractor_ibans, Unset):
            show_contractor_ibans = UNSET
        else:
            show_contractor_ibans = self.show_contractor_ibans

        show_cost_exports: bool | None | Unset
        if isinstance(self.show_cost_exports, Unset):
            show_cost_exports = UNSET
        else:
            show_cost_exports = self.show_cost_exports

        show_project_status: bool | None | Unset
        if isinstance(self.show_project_status, Unset):
            show_project_status = UNSET
        else:
            show_project_status = self.show_project_status

        slug: None | str | Unset
        if isinstance(self.slug, Unset):
            slug = UNSET
        else:
            slug = self.slug

        slugify: None | str | Unset
        if isinstance(self.slugify, Unset):
            slugify = UNSET
        else:
            slugify = self.slugify

        smtp_enabled: bool | None | Unset
        if isinstance(self.smtp_enabled, Unset):
            smtp_enabled = UNSET
        else:
            smtp_enabled = self.smtp_enabled

        split_recuperation: bool | None | Unset
        if isinstance(self.split_recuperation, Unset):
            split_recuperation = UNSET
        else:
            split_recuperation = self.split_recuperation

        split_rtt: bool | None | Unset
        if isinstance(self.split_rtt, Unset):
            split_rtt = UNSET
        else:
            split_rtt = self.split_rtt

        subcontractor_contract_item_planning: bool | None | Unset
        if isinstance(self.subcontractor_contract_item_planning, Unset):
            subcontractor_contract_item_planning = UNSET
        else:
            subcontractor_contract_item_planning = self.subcontractor_contract_item_planning

        subcontractor_planning_enabled: bool | None | Unset
        if isinstance(self.subcontractor_planning_enabled, Unset):
            subcontractor_planning_enabled = UNSET
        else:
            subcontractor_planning_enabled = self.subcontractor_planning_enabled

        suppliers_enabled: bool | None | Unset
        if isinstance(self.suppliers_enabled, Unset):
            suppliers_enabled = UNSET
        else:
            suppliers_enabled = self.suppliers_enabled

        task_estimates_enabled: bool | None | Unset
        if isinstance(self.task_estimates_enabled, Unset):
            task_estimates_enabled = UNSET
        else:
            task_estimates_enabled = self.task_estimates_enabled

        tasks_enabled: bool | None | Unset
        if isinstance(self.tasks_enabled, Unset):
            tasks_enabled = UNSET
        else:
            tasks_enabled = self.tasks_enabled

        team_level_invoice_increment: bool | None | Unset
        if isinstance(self.team_level_invoice_increment, Unset):
            team_level_invoice_increment = UNSET
        else:
            team_level_invoice_increment = self.team_level_invoice_increment

        timeoff_balances_enabled: bool | None | Unset
        if isinstance(self.timeoff_balances_enabled, Unset):
            timeoff_balances_enabled = UNSET
        else:
            timeoff_balances_enabled = self.timeoff_balances_enabled

        timeoff_drafts_enabled: bool | None | Unset
        if isinstance(self.timeoff_drafts_enabled, Unset):
            timeoff_drafts_enabled = UNSET
        else:
            timeoff_drafts_enabled = self.timeoff_drafts_enabled

        treatment_enabled: bool | None | Unset
        if isinstance(self.treatment_enabled, Unset):
            treatment_enabled = UNSET
        else:
            treatment_enabled = self.treatment_enabled

        accounting_exports_enabled: bool | None | Unset
        if isinstance(self.accounting_exports_enabled, Unset):
            accounting_exports_enabled = UNSET
        else:
            accounting_exports_enabled = self.accounting_exports_enabled

        accounting_integrations_enabled: bool | None | Unset
        if isinstance(self.accounting_integrations_enabled, Unset):
            accounting_integrations_enabled = UNSET
        else:
            accounting_integrations_enabled = self.accounting_integrations_enabled

        accounting_period: int | Unset = UNSET
        if not isinstance(self.accounting_period, Unset):
            accounting_period = self.accounting_period.value

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        all_years_invoice_increment: bool | None | Unset
        if isinstance(self.all_years_invoice_increment, Unset):
            all_years_invoice_increment = UNSET
        else:
            all_years_invoice_increment = self.all_years_invoice_increment

        allow_invoice_edit_after_valid: bool | None | Unset
        if isinstance(self.allow_invoice_edit_after_valid, Unset):
            allow_invoice_edit_after_valid = UNSET
        else:
            allow_invoice_edit_after_valid = self.allow_invoice_edit_after_valid

        annex_revisions_enabled: bool | None | Unset
        if isinstance(self.annex_revisions_enabled, Unset):
            annex_revisions_enabled = UNSET
        else:
            annex_revisions_enabled = self.annex_revisions_enabled

        auditlog_enabled: bool | None | Unset
        if isinstance(self.auditlog_enabled, Unset):
            auditlog_enabled = UNSET
        else:
            auditlog_enabled = self.auditlog_enabled

        availability_analytics_enabled: bool | None | Unset
        if isinstance(self.availability_analytics_enabled, Unset):
            availability_analytics_enabled = UNSET
        else:
            availability_analytics_enabled = self.availability_analytics_enabled

        availability_enabled: bool | None | Unset
        if isinstance(self.availability_enabled, Unset):
            availability_enabled = UNSET
        else:
            availability_enabled = self.availability_enabled

        banks: list[int | None] | None | Unset
        if isinstance(self.banks, Unset):
            banks = UNSET
        elif isinstance(self.banks, list):
            banks = []
            for banks_type_0_item_data in self.banks:
                banks_type_0_item: int | None
                banks_type_0_item = banks_type_0_item_data
                banks.append(banks_type_0_item)

        else:
            banks = self.banks

        billable_calculation: str | Unset = UNSET
        if not isinstance(self.billable_calculation, Unset):
            billable_calculation = self.billable_calculation.value

        billing_method: str | Unset = UNSET
        if not isinstance(self.billing_method, Unset):
            billing_method = self.billing_method.value

        blog_enabled: bool | None | Unset
        if isinstance(self.blog_enabled, Unset):
            blog_enabled = UNSET
        else:
            blog_enabled = self.blog_enabled

        budgets_enabled: bool | None | Unset
        if isinstance(self.budgets_enabled, Unset):
            budgets_enabled = UNSET
        else:
            budgets_enabled = self.budgets_enabled

        can_customize_invoice_codes: bool | None | Unset
        if isinstance(self.can_customize_invoice_codes, Unset):
            can_customize_invoice_codes = UNSET
        else:
            can_customize_invoice_codes = self.can_customize_invoice_codes

        can_manage_vat: bool | None | Unset
        if isinstance(self.can_manage_vat, Unset):
            can_manage_vat = UNSET
        else:
            can_manage_vat = self.can_manage_vat

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        client_groups_enabled: bool | None | Unset
        if isinstance(self.client_groups_enabled, Unset):
            client_groups_enabled = UNSET
        else:
            client_groups_enabled = self.client_groups_enabled

        close_weeks_automatically: bool | None | Unset
        if isinstance(self.close_weeks_automatically, Unset):
            close_weeks_automatically = UNSET
        else:
            close_weeks_automatically = self.close_weeks_automatically

        company_code: None | str | Unset
        if isinstance(self.company_code, Unset):
            company_code = UNSET
        else:
            company_code = self.company_code

        contacts_enabled: bool | None | Unset
        if isinstance(self.contacts_enabled, Unset):
            contacts_enabled = UNSET
        else:
            contacts_enabled = self.contacts_enabled

        continous_credit_note_code: bool | None | Unset
        if isinstance(self.continous_credit_note_code, Unset):
            continous_credit_note_code = UNSET
        else:
            continous_credit_note_code = self.continous_credit_note_code

        contractor_invoicing_enabled: bool | None | Unset
        if isinstance(self.contractor_invoicing_enabled, Unset):
            contractor_invoicing_enabled = UNSET
        else:
            contractor_invoicing_enabled = self.contractor_invoicing_enabled

        contractors_enabled: bool | None | Unset
        if isinstance(self.contractors_enabled, Unset):
            contractors_enabled = UNSET
        else:
            contractors_enabled = self.contractors_enabled

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        currency: int | None | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        currency_detail: None | str | Unset
        if isinstance(self.currency_detail, Unset):
            currency_detail = UNSET
        else:
            currency_detail = self.currency_detail

        custom_fields_enabled: bool | None | Unset
        if isinstance(self.custom_fields_enabled, Unset):
            custom_fields_enabled = UNSET
        else:
            custom_fields_enabled = self.custom_fields_enabled

        custom_fields_limit: int | None | Unset
        if isinstance(self.custom_fields_limit, Unset):
            custom_fields_limit = UNSET
        else:
            custom_fields_limit = self.custom_fields_limit

        days_invoices_past_due: int | None | Unset
        if isinstance(self.days_invoices_past_due, Unset):
            days_invoices_past_due = UNSET
        else:
            days_invoices_past_due = self.days_invoices_past_due

        deduct_direct_subcontractors: bool | None | Unset
        if isinstance(self.deduct_direct_subcontractors, Unset):
            deduct_direct_subcontractors = UNSET
        else:
            deduct_direct_subcontractors = self.deduct_direct_subcontractors

        deduct_holidays_from_overtime: bool | None | Unset
        if isinstance(self.deduct_holidays_from_overtime, Unset):
            deduct_holidays_from_overtime = UNSET
        else:
            deduct_holidays_from_overtime = self.deduct_holidays_from_overtime

        default_vacation_type: int | None | Unset
        if isinstance(self.default_vacation_type, Unset):
            default_vacation_type = UNSET
        else:
            default_vacation_type = self.default_vacation_type

        default_week_start_day: str | Unset = UNSET
        if not isinstance(self.default_week_start_day, Unset):
            default_week_start_day = self.default_week_start_day.value

        deliverables_enabled: bool | None | Unset
        if isinstance(self.deliverables_enabled, Unset):
            deliverables_enabled = UNSET
        else:
            deliverables_enabled = self.deliverables_enabled

        departments_enabled: bool | None | Unset
        if isinstance(self.departments_enabled, Unset):
            departments_enabled = UNSET
        else:
            departments_enabled = self.departments_enabled

        is_consolidated_invoice_items: bool | None | Unset
        if isinstance(self.is_consolidated_invoice_items, Unset):
            is_consolidated_invoice_items = UNSET
        else:
            is_consolidated_invoice_items = self.is_consolidated_invoice_items

        sync_period_progress_with_time_entry: bool | None | Unset
        if isinstance(self.sync_period_progress_with_time_entry, Unset):
            sync_period_progress_with_time_entry = UNSET
        else:
            sync_period_progress_with_time_entry = self.sync_period_progress_with_time_entry

        sync_project_dates_with_phases: bool | None | Unset
        if isinstance(self.sync_project_dates_with_phases, Unset):
            sync_project_dates_with_phases = UNSET
        else:
            sync_project_dates_with_phases = self.sync_project_dates_with_phases

        discount_future_timeoff_requests: bool | None | Unset
        if isinstance(self.discount_future_timeoff_requests, Unset):
            discount_future_timeoff_requests = UNSET
        else:
            discount_future_timeoff_requests = self.discount_future_timeoff_requests

        display_project_id: bool | None | Unset
        if isinstance(self.display_project_id, Unset):
            display_project_id = UNSET
        else:
            display_project_id = self.display_project_id

        enable_dynamic_weekly_hours_limit: bool | None | Unset
        if isinstance(self.enable_dynamic_weekly_hours_limit, Unset):
            enable_dynamic_weekly_hours_limit = UNSET
        else:
            enable_dynamic_weekly_hours_limit = self.enable_dynamic_weekly_hours_limit

        enable_invoice_prior_dating: bool | None | Unset
        if isinstance(self.enable_invoice_prior_dating, Unset):
            enable_invoice_prior_dating = UNSET
        else:
            enable_invoice_prior_dating = self.enable_invoice_prior_dating

        exceptional_timeoff: bool | None | Unset
        if isinstance(self.exceptional_timeoff, Unset):
            exceptional_timeoff = UNSET
        else:
            exceptional_timeoff = self.exceptional_timeoff

        expenses_enabled: bool | None | Unset
        if isinstance(self.expenses_enabled, Unset):
            expenses_enabled = UNSET
        else:
            expenses_enabled = self.expenses_enabled

        fees_enabled: bool | None | Unset
        if isinstance(self.fees_enabled, Unset):
            fees_enabled = UNSET
        else:
            fees_enabled = self.fees_enabled

        ffne_enabled: bool | None | Unset
        if isinstance(self.ffne_enabled, Unset):
            ffne_enabled = UNSET
        else:
            ffne_enabled = self.ffne_enabled

        files_enabled: bool | None | Unset
        if isinstance(self.files_enabled, Unset):
            files_enabled = UNSET
        else:
            files_enabled = self.files_enabled

        finance_enabled: bool | None | Unset
        if isinstance(self.finance_enabled, Unset):
            finance_enabled = UNSET
        else:
            finance_enabled = self.finance_enabled

        fixed_cost_month_mode: bool | None | Unset
        if isinstance(self.fixed_cost_month_mode, Unset):
            fixed_cost_month_mode = UNSET
        else:
            fixed_cost_month_mode = self.fixed_cost_month_mode

        forecast_rules_enabled: bool | None | Unset
        if isinstance(self.forecast_rules_enabled, Unset):
            forecast_rules_enabled = UNSET
        else:
            forecast_rules_enabled = self.forecast_rules_enabled

        freelancers_enabled: bool | None | Unset
        if isinstance(self.freelancers_enabled, Unset):
            freelancers_enabled = UNSET
        else:
            freelancers_enabled = self.freelancers_enabled

        has_support_enabled: None | str | Unset
        if isinstance(self.has_support_enabled, Unset):
            has_support_enabled = UNSET
        else:
            has_support_enabled = self.has_support_enabled

        hours_enabled: bool | None | Unset
        if isinstance(self.hours_enabled, Unset):
            hours_enabled = UNSET
        else:
            hours_enabled = self.hours_enabled

        hours_production_enabled: bool | None | Unset
        if isinstance(self.hours_production_enabled, Unset):
            hours_production_enabled = UNSET
        else:
            hours_production_enabled = self.hours_production_enabled

        insourcing_projections_enabled: bool | None | Unset
        if isinstance(self.insourcing_projections_enabled, Unset):
            insourcing_projections_enabled = UNSET
        else:
            insourcing_projections_enabled = self.insourcing_projections_enabled

        interval: str | Unset = UNSET
        if not isinstance(self.interval, Unset):
            interval = self.interval.value

        invoice_email_from: None | str | Unset
        if isinstance(self.invoice_email_from, Unset):
            invoice_email_from = UNSET
        else:
            invoice_email_from = self.invoice_email_from

        invoice_email_from_display: None | str | Unset
        if isinstance(self.invoice_email_from_display, Unset):
            invoice_email_from_display = UNSET
        else:
            invoice_email_from_display = self.invoice_email_from_display

        invoice_followups_enabled: bool | None | Unset
        if isinstance(self.invoice_followups_enabled, Unset):
            invoice_followups_enabled = UNSET
        else:
            invoice_followups_enabled = self.invoice_followups_enabled

        invoice_increment_start: int | None | Unset
        if isinstance(self.invoice_increment_start, Unset):
            invoice_increment_start = UNSET
        else:
            invoice_increment_start = self.invoice_increment_start

        quote_increment_start: int | None | Unset
        if isinstance(self.quote_increment_start, Unset):
            quote_increment_start = UNSET
        else:
            quote_increment_start = self.quote_increment_start

        invoice_order_by: str | Unset = UNSET
        if not isinstance(self.invoice_order_by, Unset):
            invoice_order_by = self.invoice_order_by.value

        invoice_sending_enabled: bool | None | Unset
        if isinstance(self.invoice_sending_enabled, Unset):
            invoice_sending_enabled = UNSET
        else:
            invoice_sending_enabled = self.invoice_sending_enabled

        invoice_separator: str | Unset = UNSET
        if not isinstance(self.invoice_separator, Unset):
            invoice_separator = self.invoice_separator.value

        invoicing_compliance_enabled: bool | None | Unset
        if isinstance(self.invoicing_compliance_enabled, Unset):
            invoicing_compliance_enabled = UNSET
        else:
            invoicing_compliance_enabled = self.invoicing_compliance_enabled

        invoicing_enabled: bool | None | Unset
        if isinstance(self.invoicing_enabled, Unset):
            invoicing_enabled = UNSET
        else:
            invoicing_enabled = self.invoicing_enabled

        is_active_subscription: bool | None | Unset
        if isinstance(self.is_active_subscription, Unset):
            is_active_subscription = UNSET
        else:
            is_active_subscription = self.is_active_subscription

        is_demo: bool | None | Unset
        if isinstance(self.is_demo, Unset):
            is_demo = UNSET
        else:
            is_demo = self.is_demo

        is_trial: bool | None | Unset
        if isinstance(self.is_trial, Unset):
            is_trial = UNSET
        else:
            is_trial = self.is_trial

        trial_end: None | str | Unset
        if isinstance(self.trial_end, Unset):
            trial_end = UNSET
        elif isinstance(self.trial_end, datetime.date):
            trial_end = self.trial_end.isoformat()
        else:
            trial_end = self.trial_end

        trips_enabled: bool | None | Unset
        if isinstance(self.trips_enabled, Unset):
            trips_enabled = UNSET
        else:
            trips_enabled = self.trips_enabled

        use_calculated_overtime: bool | None | Unset
        if isinstance(self.use_calculated_overtime, Unset):
            use_calculated_overtime = UNSET
        else:
            use_calculated_overtime = self.use_calculated_overtime

        use_timelog_increments: bool | None | Unset
        if isinstance(self.use_timelog_increments, Unset):
            use_timelog_increments = UNSET
        else:
            use_timelog_increments = self.use_timelog_increments

        use_weekly_overtime: bool | None | Unset
        if isinstance(self.use_weekly_overtime, Unset):
            use_weekly_overtime = UNSET
        else:
            use_weekly_overtime = self.use_weekly_overtime

        validate_weeks_automatically: bool | None | Unset
        if isinstance(self.validate_weeks_automatically, Unset):
            validate_weeks_automatically = UNSET
        else:
            validate_weeks_automatically = self.validate_weeks_automatically

        validate_weeks_automatically_days_nb: int | None | Unset
        if isinstance(self.validate_weeks_automatically_days_nb, Unset):
            validate_weeks_automatically_days_nb = UNSET
        else:
            validate_weeks_automatically_days_nb = self.validate_weeks_automatically_days_nb

        validation_enabled: bool | None | Unset
        if isinstance(self.validation_enabled, Unset):
            validation_enabled = UNSET
        else:
            validation_enabled = self.validation_enabled

        view_as_permissions_enabled: bool | None | Unset
        if isinstance(self.view_as_permissions_enabled, Unset):
            view_as_permissions_enabled = UNSET
        else:
            view_as_permissions_enabled = self.view_as_permissions_enabled

        week_structure_configs_enabled: bool | None | Unset
        if isinstance(self.week_structure_configs_enabled, Unset):
            week_structure_configs_enabled = UNSET
        else:
            week_structure_configs_enabled = self.week_structure_configs_enabled

        with_unallocated_payroll: bool | None | Unset
        if isinstance(self.with_unallocated_payroll, Unset):
            with_unallocated_payroll = UNSET
        else:
            with_unallocated_payroll = self.with_unallocated_payroll

        fixed_cost_method: str | Unset = UNSET
        if not isinstance(self.fixed_cost_method, Unset):
            fixed_cost_method = self.fixed_cost_method.value

        use_worklogs_for_payroll_cost: bool | None | Unset
        if isinstance(self.use_worklogs_for_payroll_cost, Unset):
            use_worklogs_for_payroll_cost = UNSET
        else:
            use_worklogs_for_payroll_cost = self.use_worklogs_for_payroll_cost

        individualized_vat: bool | None | Unset
        if isinstance(self.individualized_vat, Unset):
            individualized_vat = UNSET
        else:
            individualized_vat = self.individualized_vat

        has_chat_enabled: None | str | Unset
        if isinstance(self.has_chat_enabled, Unset):
            has_chat_enabled = UNSET
        else:
            has_chat_enabled = self.has_chat_enabled

        chargebee_customer_id: None | str | Unset
        if isinstance(self.chargebee_customer_id, Unset):
            chargebee_customer_id = UNSET
        else:
            chargebee_customer_id = self.chargebee_customer_id

        team_limit: int | None | Unset
        if isinstance(self.team_limit, Unset):
            team_limit = UNSET
        else:
            team_limit = self.team_limit

        user_limit: int | None | Unset
        if isinstance(self.user_limit, Unset):
            user_limit = UNSET
        else:
            user_limit = self.user_limit

        can_add_users: None | str | Unset
        if isinstance(self.can_add_users, Unset):
            can_add_users = UNSET
        else:
            can_add_users = self.can_add_users

        seats_used: None | str | Unset
        if isinstance(self.seats_used, Unset):
            seats_used = UNSET
        else:
            seats_used = self.seats_used

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if country is not UNSET:
            field_dict["country"] = country
        if is_user_period_budget_sync_enabled is not UNSET:
            field_dict["is_user_period_budget_sync_enabled"] = is_user_period_budget_sync_enabled
        if jobs_enabled is not UNSET:
            field_dict["jobs_enabled"] = jobs_enabled
        if leads_enabled is not UNSET:
            field_dict["leads_enabled"] = leads_enabled
        if leads_revenue_enabled is not UNSET:
            field_dict["leads_revenue_enabled"] = leads_revenue_enabled
        if logo is not UNSET:
            field_dict["logo"] = logo
        if managed_contracts_enabled is not UNSET:
            field_dict["managed_contracts_enabled"] = managed_contracts_enabled
        if mandate_fees_enabled is not UNSET:
            field_dict["mandate_fees_enabled"] = mandate_fees_enabled
        if margin_focus is not UNSET:
            field_dict["margin_focus"] = margin_focus
        if multi_client_billing_enabled is not UNSET:
            field_dict["multi_client_billing_enabled"] = multi_client_billing_enabled
        if multi_tax_enabled is not UNSET:
            field_dict["multi_tax_enabled"] = multi_tax_enabled
        if multi_user_hours_logging is not UNSET:
            field_dict["multi_user_hours_logging"] = multi_user_hours_logging
        if name is not UNSET:
            field_dict["name"] = name
        if order_projects_by_code is not UNSET:
            field_dict["order_projects_by_code"] = order_projects_by_code
        if org_size is not UNSET:
            field_dict["org_size"] = org_size
        if org_type is not UNSET:
            field_dict["org_type"] = org_type
        if org_types is not UNSET:
            field_dict["org_types"] = org_types
        if partial_balance_accumulation_enabled is not UNSET:
            field_dict["partial_balance_accumulation_enabled"] = (
                partial_balance_accumulation_enabled
            )
        if payroll_elements_enabled is not UNSET:
            field_dict["payroll_elements_enabled"] = payroll_elements_enabled
        if personnel_enabled is not UNSET:
            field_dict["personnel_enabled"] = personnel_enabled
        if pk is not UNSET:
            field_dict["pk"] = pk
        if plan is not UNSET:
            field_dict["plan"] = plan
        if plan_code_format is not UNSET:
            field_dict["plan_code_format"] = plan_code_format
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if production_revenue_enabled is not UNSET:
            field_dict["production_revenue_enabled"] = production_revenue_enabled
        if project_ordering is not UNSET:
            field_dict["project_ordering"] = project_ordering
        if project_projected_internal_costs_method is not UNSET:
            field_dict["project_projected_internal_costs_method"] = (
                project_projected_internal_costs_method
            )
        if projections_enabled is not UNSET:
            field_dict["projections_enabled"] = projections_enabled
        if promo_code is not UNSET:
            field_dict["promo_code"] = promo_code
        if province is not UNSET:
            field_dict["province"] = province
        if public_indices_enabled is not UNSET:
            field_dict["public_indices_enabled"] = public_indices_enabled
        if recuperation_enabled is not UNSET:
            field_dict["recuperation_enabled"] = recuperation_enabled
        if remote_work_enabled is not UNSET:
            field_dict["remote_work_enabled"] = remote_work_enabled
        if remove_canceled_invoices_from_revenue is not UNSET:
            field_dict["remove_canceled_invoices_from_revenue"] = (
                remove_canceled_invoices_from_revenue
            )
        if reports_enabled is not UNSET:
            field_dict["reports_enabled"] = reports_enabled
        if resource_planning_pct_mode is not UNSET:
            field_dict["resource_planning_pct_mode"] = resource_planning_pct_mode
        if revenue_adjustment_enabled is not UNSET:
            field_dict["revenue_adjustment_enabled"] = revenue_adjustment_enabled
        if reviews_enabled is not UNSET:
            field_dict["reviews_enabled"] = reviews_enabled
        if rtt_enabled is not UNSET:
            field_dict["rtt_enabled"] = rtt_enabled
        if show_contractor_ibans is not UNSET:
            field_dict["show_contractor_ibans"] = show_contractor_ibans
        if show_cost_exports is not UNSET:
            field_dict["show_cost_exports"] = show_cost_exports
        if show_project_status is not UNSET:
            field_dict["show_project_status"] = show_project_status
        if slug is not UNSET:
            field_dict["slug"] = slug
        if slugify is not UNSET:
            field_dict["slugify"] = slugify
        if smtp_enabled is not UNSET:
            field_dict["smtp_enabled"] = smtp_enabled
        if split_recuperation is not UNSET:
            field_dict["split_recuperation"] = split_recuperation
        if split_rtt is not UNSET:
            field_dict["split_rtt"] = split_rtt
        if subcontractor_contract_item_planning is not UNSET:
            field_dict["subcontractor_contract_item_planning"] = (
                subcontractor_contract_item_planning
            )
        if subcontractor_planning_enabled is not UNSET:
            field_dict["subcontractor_planning_enabled"] = subcontractor_planning_enabled
        if suppliers_enabled is not UNSET:
            field_dict["suppliers_enabled"] = suppliers_enabled
        if task_estimates_enabled is not UNSET:
            field_dict["task_estimates_enabled"] = task_estimates_enabled
        if tasks_enabled is not UNSET:
            field_dict["tasks_enabled"] = tasks_enabled
        if team_level_invoice_increment is not UNSET:
            field_dict["team_level_invoice_increment"] = team_level_invoice_increment
        if timeoff_balances_enabled is not UNSET:
            field_dict["timeoff_balances_enabled"] = timeoff_balances_enabled
        if timeoff_drafts_enabled is not UNSET:
            field_dict["timeoff_drafts_enabled"] = timeoff_drafts_enabled
        if treatment_enabled is not UNSET:
            field_dict["treatment_enabled"] = treatment_enabled
        if accounting_exports_enabled is not UNSET:
            field_dict["accounting_exports_enabled"] = accounting_exports_enabled
        if accounting_integrations_enabled is not UNSET:
            field_dict["accounting_integrations_enabled"] = accounting_integrations_enabled
        if accounting_period is not UNSET:
            field_dict["accounting_period"] = accounting_period
        if address is not UNSET:
            field_dict["address"] = address
        if all_years_invoice_increment is not UNSET:
            field_dict["all_years_invoice_increment"] = all_years_invoice_increment
        if allow_invoice_edit_after_valid is not UNSET:
            field_dict["allow_invoice_edit_after_valid"] = allow_invoice_edit_after_valid
        if annex_revisions_enabled is not UNSET:
            field_dict["annex_revisions_enabled"] = annex_revisions_enabled
        if auditlog_enabled is not UNSET:
            field_dict["auditlog_enabled"] = auditlog_enabled
        if availability_analytics_enabled is not UNSET:
            field_dict["availability_analytics_enabled"] = availability_analytics_enabled
        if availability_enabled is not UNSET:
            field_dict["availability_enabled"] = availability_enabled
        if banks is not UNSET:
            field_dict["banks"] = banks
        if billable_calculation is not UNSET:
            field_dict["billable_calculation"] = billable_calculation
        if billing_method is not UNSET:
            field_dict["billing_method"] = billing_method
        if blog_enabled is not UNSET:
            field_dict["blog_enabled"] = blog_enabled
        if budgets_enabled is not UNSET:
            field_dict["budgets_enabled"] = budgets_enabled
        if can_customize_invoice_codes is not UNSET:
            field_dict["can_customize_invoice_codes"] = can_customize_invoice_codes
        if can_manage_vat is not UNSET:
            field_dict["can_manage_vat"] = can_manage_vat
        if city is not UNSET:
            field_dict["city"] = city
        if client_groups_enabled is not UNSET:
            field_dict["client_groups_enabled"] = client_groups_enabled
        if close_weeks_automatically is not UNSET:
            field_dict["close_weeks_automatically"] = close_weeks_automatically
        if company_code is not UNSET:
            field_dict["company_code"] = company_code
        if contacts_enabled is not UNSET:
            field_dict["contacts_enabled"] = contacts_enabled
        if continous_credit_note_code is not UNSET:
            field_dict["continous_credit_note_code"] = continous_credit_note_code
        if contractor_invoicing_enabled is not UNSET:
            field_dict["contractor_invoicing_enabled"] = contractor_invoicing_enabled
        if contractors_enabled is not UNSET:
            field_dict["contractors_enabled"] = contractors_enabled
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if currency is not UNSET:
            field_dict["currency"] = currency
        if currency_detail is not UNSET:
            field_dict["currency_detail"] = currency_detail
        if custom_fields_enabled is not UNSET:
            field_dict["custom_fields_enabled"] = custom_fields_enabled
        if custom_fields_limit is not UNSET:
            field_dict["custom_fields_limit"] = custom_fields_limit
        if days_invoices_past_due is not UNSET:
            field_dict["days_invoices_past_due"] = days_invoices_past_due
        if deduct_direct_subcontractors is not UNSET:
            field_dict["deduct_direct_subcontractors"] = deduct_direct_subcontractors
        if deduct_holidays_from_overtime is not UNSET:
            field_dict["deduct_holidays_from_overtime"] = deduct_holidays_from_overtime
        if default_vacation_type is not UNSET:
            field_dict["default_vacation_type"] = default_vacation_type
        if default_week_start_day is not UNSET:
            field_dict["default_week_start_day"] = default_week_start_day
        if deliverables_enabled is not UNSET:
            field_dict["deliverables_enabled"] = deliverables_enabled
        if departments_enabled is not UNSET:
            field_dict["departments_enabled"] = departments_enabled
        if is_consolidated_invoice_items is not UNSET:
            field_dict["is_consolidated_invoice_items"] = is_consolidated_invoice_items
        if sync_period_progress_with_time_entry is not UNSET:
            field_dict["sync_period_progress_with_time_entry"] = (
                sync_period_progress_with_time_entry
            )
        if sync_project_dates_with_phases is not UNSET:
            field_dict["sync_project_dates_with_phases"] = sync_project_dates_with_phases
        if discount_future_timeoff_requests is not UNSET:
            field_dict["discount_future_timeoff_requests"] = discount_future_timeoff_requests
        if display_project_id is not UNSET:
            field_dict["display_project_id"] = display_project_id
        if enable_dynamic_weekly_hours_limit is not UNSET:
            field_dict["enable_dynamic_weekly_hours_limit"] = enable_dynamic_weekly_hours_limit
        if enable_invoice_prior_dating is not UNSET:
            field_dict["enable_invoice_prior_dating"] = enable_invoice_prior_dating
        if exceptional_timeoff is not UNSET:
            field_dict["exceptional_timeoff"] = exceptional_timeoff
        if expenses_enabled is not UNSET:
            field_dict["expenses_enabled"] = expenses_enabled
        if fees_enabled is not UNSET:
            field_dict["fees_enabled"] = fees_enabled
        if ffne_enabled is not UNSET:
            field_dict["ffne_enabled"] = ffne_enabled
        if files_enabled is not UNSET:
            field_dict["files_enabled"] = files_enabled
        if finance_enabled is not UNSET:
            field_dict["finance_enabled"] = finance_enabled
        if fixed_cost_month_mode is not UNSET:
            field_dict["fixed_cost_month_mode"] = fixed_cost_month_mode
        if forecast_rules_enabled is not UNSET:
            field_dict["forecast_rules_enabled"] = forecast_rules_enabled
        if freelancers_enabled is not UNSET:
            field_dict["freelancers_enabled"] = freelancers_enabled
        if has_support_enabled is not UNSET:
            field_dict["has_support_enabled"] = has_support_enabled
        if hours_enabled is not UNSET:
            field_dict["hours_enabled"] = hours_enabled
        if hours_production_enabled is not UNSET:
            field_dict["hours_production_enabled"] = hours_production_enabled
        if insourcing_projections_enabled is not UNSET:
            field_dict["insourcing_projections_enabled"] = insourcing_projections_enabled
        if interval is not UNSET:
            field_dict["interval"] = interval
        if invoice_email_from is not UNSET:
            field_dict["invoice_email_from"] = invoice_email_from
        if invoice_email_from_display is not UNSET:
            field_dict["invoice_email_from_display"] = invoice_email_from_display
        if invoice_followups_enabled is not UNSET:
            field_dict["invoice_followups_enabled"] = invoice_followups_enabled
        if invoice_increment_start is not UNSET:
            field_dict["invoice_increment_start"] = invoice_increment_start
        if quote_increment_start is not UNSET:
            field_dict["quote_increment_start"] = quote_increment_start
        if invoice_order_by is not UNSET:
            field_dict["invoice_order_by"] = invoice_order_by
        if invoice_sending_enabled is not UNSET:
            field_dict["invoice_sending_enabled"] = invoice_sending_enabled
        if invoice_separator is not UNSET:
            field_dict["invoice_separator"] = invoice_separator
        if invoicing_compliance_enabled is not UNSET:
            field_dict["invoicing_compliance_enabled"] = invoicing_compliance_enabled
        if invoicing_enabled is not UNSET:
            field_dict["invoicing_enabled"] = invoicing_enabled
        if is_active_subscription is not UNSET:
            field_dict["is_active_subscription"] = is_active_subscription
        if is_demo is not UNSET:
            field_dict["is_demo"] = is_demo
        if is_trial is not UNSET:
            field_dict["is_trial"] = is_trial
        if trial_end is not UNSET:
            field_dict["trial_end"] = trial_end
        if trips_enabled is not UNSET:
            field_dict["trips_enabled"] = trips_enabled
        if use_calculated_overtime is not UNSET:
            field_dict["use_calculated_overtime"] = use_calculated_overtime
        if use_timelog_increments is not UNSET:
            field_dict["use_timelog_increments"] = use_timelog_increments
        if use_weekly_overtime is not UNSET:
            field_dict["use_weekly_overtime"] = use_weekly_overtime
        if validate_weeks_automatically is not UNSET:
            field_dict["validate_weeks_automatically"] = validate_weeks_automatically
        if validate_weeks_automatically_days_nb is not UNSET:
            field_dict["validate_weeks_automatically_days_nb"] = (
                validate_weeks_automatically_days_nb
            )
        if validation_enabled is not UNSET:
            field_dict["validation_enabled"] = validation_enabled
        if view_as_permissions_enabled is not UNSET:
            field_dict["view_as_permissions_enabled"] = view_as_permissions_enabled
        if week_structure_configs_enabled is not UNSET:
            field_dict["week_structure_configs_enabled"] = week_structure_configs_enabled
        if with_unallocated_payroll is not UNSET:
            field_dict["with_unallocated_payroll"] = with_unallocated_payroll
        if fixed_cost_method is not UNSET:
            field_dict["fixed_cost_method"] = fixed_cost_method
        if use_worklogs_for_payroll_cost is not UNSET:
            field_dict["use_worklogs_for_payroll_cost"] = use_worklogs_for_payroll_cost
        if individualized_vat is not UNSET:
            field_dict["individualized_vat"] = individualized_vat
        if has_chat_enabled is not UNSET:
            field_dict["has_chat_enabled"] = has_chat_enabled
        if chargebee_customer_id is not UNSET:
            field_dict["chargebee_customer_id"] = chargebee_customer_id
        if team_limit is not UNSET:
            field_dict["team_limit"] = team_limit
        if user_limit is not UNSET:
            field_dict["user_limit"] = user_limit
        if can_add_users is not UNSET:
            field_dict["can_add_users"] = can_add_users
        if seats_used is not UNSET:
            field_dict["seats_used"] = seats_used

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_absolute_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        absolute_url = _parse_absolute_url(d.pop("absolute_url", UNSET))

        _country = d.pop("country", UNSET)
        country: OrganizationOutputCountry | Unset
        if isinstance(_country, Unset):
            country = UNSET
        else:
            country = OrganizationOutputCountry(_country)

        def _parse_is_user_period_budget_sync_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_user_period_budget_sync_enabled = _parse_is_user_period_budget_sync_enabled(
            d.pop("is_user_period_budget_sync_enabled", UNSET)
        )

        def _parse_jobs_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        jobs_enabled = _parse_jobs_enabled(d.pop("jobs_enabled", UNSET))

        def _parse_leads_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        leads_enabled = _parse_leads_enabled(d.pop("leads_enabled", UNSET))

        def _parse_leads_revenue_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        leads_revenue_enabled = _parse_leads_revenue_enabled(d.pop("leads_revenue_enabled", UNSET))

        def _parse_logo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo = _parse_logo(d.pop("logo", UNSET))

        def _parse_managed_contracts_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        managed_contracts_enabled = _parse_managed_contracts_enabled(
            d.pop("managed_contracts_enabled", UNSET)
        )

        def _parse_mandate_fees_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mandate_fees_enabled = _parse_mandate_fees_enabled(d.pop("mandate_fees_enabled", UNSET))

        def _parse_margin_focus(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        margin_focus = _parse_margin_focus(d.pop("margin_focus", UNSET))

        def _parse_multi_client_billing_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multi_client_billing_enabled = _parse_multi_client_billing_enabled(
            d.pop("multi_client_billing_enabled", UNSET)
        )

        def _parse_multi_tax_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multi_tax_enabled = _parse_multi_tax_enabled(d.pop("multi_tax_enabled", UNSET))

        def _parse_multi_user_hours_logging(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multi_user_hours_logging = _parse_multi_user_hours_logging(
            d.pop("multi_user_hours_logging", UNSET)
        )

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_order_projects_by_code(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        order_projects_by_code = _parse_order_projects_by_code(
            d.pop("order_projects_by_code", UNSET)
        )

        def _parse_org_size(
            data: object,
        ) -> (
            None
            | OrganizationOutputOrgSizeType1
            | OrganizationOutputOrgSizeType2Type1
            | OrganizationOutputOrgSizeType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                org_size_type_1 = OrganizationOutputOrgSizeType1(data)

                return org_size_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                org_size_type_2_type_1 = OrganizationOutputOrgSizeType2Type1(data)

                return org_size_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                org_size_type_3_type_1 = OrganizationOutputOrgSizeType3Type1(data)

                return org_size_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | OrganizationOutputOrgSizeType1
                | OrganizationOutputOrgSizeType2Type1
                | OrganizationOutputOrgSizeType3Type1
                | Unset,
                data,
            )

        org_size = _parse_org_size(d.pop("org_size", UNSET))

        def _parse_org_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        org_type = _parse_org_type(d.pop("org_type", UNSET))

        def _parse_org_types(
            data: object,
        ) -> list[OrganizationOutputOrgTypesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                org_types_type_0 = []
                _org_types_type_0 = data
                for org_types_type_0_item_data in _org_types_type_0:
                    org_types_type_0_item = OrganizationOutputOrgTypesType0Item(
                        org_types_type_0_item_data
                    )

                    org_types_type_0.append(org_types_type_0_item)

                return org_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrganizationOutputOrgTypesType0Item] | None | Unset, data)

        org_types = _parse_org_types(d.pop("org_types", UNSET))

        def _parse_partial_balance_accumulation_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        partial_balance_accumulation_enabled = _parse_partial_balance_accumulation_enabled(
            d.pop("partial_balance_accumulation_enabled", UNSET)
        )

        def _parse_payroll_elements_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        payroll_elements_enabled = _parse_payroll_elements_enabled(
            d.pop("payroll_elements_enabled", UNSET)
        )

        def _parse_personnel_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        personnel_enabled = _parse_personnel_enabled(d.pop("personnel_enabled", UNSET))

        def _parse_pk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pk = _parse_pk(d.pop("pk", UNSET))

        _plan = d.pop("plan", UNSET)
        plan: OrganizationOutputPlan | Unset
        if isinstance(_plan, Unset):
            plan = UNSET
        else:
            plan = OrganizationOutputPlan(_plan)

        def _parse_plan_code_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_code_format = _parse_plan_code_format(d.pop("plan_code_format", UNSET))

        def _parse_postal_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        postal_code = _parse_postal_code(d.pop("postal_code", UNSET))

        def _parse_production_revenue_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        production_revenue_enabled = _parse_production_revenue_enabled(
            d.pop("production_revenue_enabled", UNSET)
        )

        def _parse_project_ordering(
            data: object,
        ) -> (
            None
            | OrganizationOutputProjectOrderingType1
            | OrganizationOutputProjectOrderingType2Type1
            | OrganizationOutputProjectOrderingType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_ordering_type_1 = OrganizationOutputProjectOrderingType1(data)

                return project_ordering_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_ordering_type_2_type_1 = OrganizationOutputProjectOrderingType2Type1(data)

                return project_ordering_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_ordering_type_3_type_1 = OrganizationOutputProjectOrderingType3Type1(data)

                return project_ordering_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | OrganizationOutputProjectOrderingType1
                | OrganizationOutputProjectOrderingType2Type1
                | OrganizationOutputProjectOrderingType3Type1
                | Unset,
                data,
            )

        project_ordering = _parse_project_ordering(d.pop("project_ordering", UNSET))

        _project_projected_internal_costs_method = d.pop(
            "project_projected_internal_costs_method", UNSET
        )
        project_projected_internal_costs_method: (
            OrganizationOutputProjectProjectedInternalCostsMethod | Unset
        )
        if isinstance(_project_projected_internal_costs_method, Unset):
            project_projected_internal_costs_method = UNSET
        else:
            project_projected_internal_costs_method = (
                OrganizationOutputProjectProjectedInternalCostsMethod(
                    _project_projected_internal_costs_method
                )
            )

        def _parse_projections_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        projections_enabled = _parse_projections_enabled(d.pop("projections_enabled", UNSET))

        def _parse_promo_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promo_code = _parse_promo_code(d.pop("promo_code", UNSET))

        def _parse_province(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        province = _parse_province(d.pop("province", UNSET))

        def _parse_public_indices_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        public_indices_enabled = _parse_public_indices_enabled(
            d.pop("public_indices_enabled", UNSET)
        )

        def _parse_recuperation_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        recuperation_enabled = _parse_recuperation_enabled(d.pop("recuperation_enabled", UNSET))

        def _parse_remote_work_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        remote_work_enabled = _parse_remote_work_enabled(d.pop("remote_work_enabled", UNSET))

        def _parse_remove_canceled_invoices_from_revenue(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        remove_canceled_invoices_from_revenue = _parse_remove_canceled_invoices_from_revenue(
            d.pop("remove_canceled_invoices_from_revenue", UNSET)
        )

        def _parse_reports_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        reports_enabled = _parse_reports_enabled(d.pop("reports_enabled", UNSET))

        def _parse_resource_planning_pct_mode(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        resource_planning_pct_mode = _parse_resource_planning_pct_mode(
            d.pop("resource_planning_pct_mode", UNSET)
        )

        def _parse_revenue_adjustment_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        revenue_adjustment_enabled = _parse_revenue_adjustment_enabled(
            d.pop("revenue_adjustment_enabled", UNSET)
        )

        def _parse_reviews_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        reviews_enabled = _parse_reviews_enabled(d.pop("reviews_enabled", UNSET))

        def _parse_rtt_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        rtt_enabled = _parse_rtt_enabled(d.pop("rtt_enabled", UNSET))

        def _parse_show_contractor_ibans(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_contractor_ibans = _parse_show_contractor_ibans(d.pop("show_contractor_ibans", UNSET))

        def _parse_show_cost_exports(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_cost_exports = _parse_show_cost_exports(d.pop("show_cost_exports", UNSET))

        def _parse_show_project_status(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_project_status = _parse_show_project_status(d.pop("show_project_status", UNSET))

        def _parse_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slug = _parse_slug(d.pop("slug", UNSET))

        def _parse_slugify(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slugify = _parse_slugify(d.pop("slugify", UNSET))

        def _parse_smtp_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        smtp_enabled = _parse_smtp_enabled(d.pop("smtp_enabled", UNSET))

        def _parse_split_recuperation(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        split_recuperation = _parse_split_recuperation(d.pop("split_recuperation", UNSET))

        def _parse_split_rtt(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        split_rtt = _parse_split_rtt(d.pop("split_rtt", UNSET))

        def _parse_subcontractor_contract_item_planning(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        subcontractor_contract_item_planning = _parse_subcontractor_contract_item_planning(
            d.pop("subcontractor_contract_item_planning", UNSET)
        )

        def _parse_subcontractor_planning_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        subcontractor_planning_enabled = _parse_subcontractor_planning_enabled(
            d.pop("subcontractor_planning_enabled", UNSET)
        )

        def _parse_suppliers_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        suppliers_enabled = _parse_suppliers_enabled(d.pop("suppliers_enabled", UNSET))

        def _parse_task_estimates_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        task_estimates_enabled = _parse_task_estimates_enabled(
            d.pop("task_estimates_enabled", UNSET)
        )

        def _parse_tasks_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        tasks_enabled = _parse_tasks_enabled(d.pop("tasks_enabled", UNSET))

        def _parse_team_level_invoice_increment(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        team_level_invoice_increment = _parse_team_level_invoice_increment(
            d.pop("team_level_invoice_increment", UNSET)
        )

        def _parse_timeoff_balances_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        timeoff_balances_enabled = _parse_timeoff_balances_enabled(
            d.pop("timeoff_balances_enabled", UNSET)
        )

        def _parse_timeoff_drafts_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        timeoff_drafts_enabled = _parse_timeoff_drafts_enabled(
            d.pop("timeoff_drafts_enabled", UNSET)
        )

        def _parse_treatment_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        treatment_enabled = _parse_treatment_enabled(d.pop("treatment_enabled", UNSET))

        def _parse_accounting_exports_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        accounting_exports_enabled = _parse_accounting_exports_enabled(
            d.pop("accounting_exports_enabled", UNSET)
        )

        def _parse_accounting_integrations_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        accounting_integrations_enabled = _parse_accounting_integrations_enabled(
            d.pop("accounting_integrations_enabled", UNSET)
        )

        _accounting_period = d.pop("accounting_period", UNSET)
        accounting_period: OrganizationOutputAccountingPeriod | Unset
        if isinstance(_accounting_period, Unset):
            accounting_period = UNSET
        else:
            accounting_period = OrganizationOutputAccountingPeriod(_accounting_period)

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_all_years_invoice_increment(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        all_years_invoice_increment = _parse_all_years_invoice_increment(
            d.pop("all_years_invoice_increment", UNSET)
        )

        def _parse_allow_invoice_edit_after_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_invoice_edit_after_valid = _parse_allow_invoice_edit_after_valid(
            d.pop("allow_invoice_edit_after_valid", UNSET)
        )

        def _parse_annex_revisions_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        annex_revisions_enabled = _parse_annex_revisions_enabled(
            d.pop("annex_revisions_enabled", UNSET)
        )

        def _parse_auditlog_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auditlog_enabled = _parse_auditlog_enabled(d.pop("auditlog_enabled", UNSET))

        def _parse_availability_analytics_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        availability_analytics_enabled = _parse_availability_analytics_enabled(
            d.pop("availability_analytics_enabled", UNSET)
        )

        def _parse_availability_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        availability_enabled = _parse_availability_enabled(d.pop("availability_enabled", UNSET))

        def _parse_banks(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                banks_type_0 = []
                _banks_type_0 = data
                for banks_type_0_item_data in _banks_type_0:

                    def _parse_banks_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    banks_type_0_item = _parse_banks_type_0_item(banks_type_0_item_data)

                    banks_type_0.append(banks_type_0_item)

                return banks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        banks = _parse_banks(d.pop("banks", UNSET))

        _billable_calculation = d.pop("billable_calculation", UNSET)
        billable_calculation: OrganizationOutputBillableCalculation | Unset
        if isinstance(_billable_calculation, Unset):
            billable_calculation = UNSET
        else:
            billable_calculation = OrganizationOutputBillableCalculation(_billable_calculation)

        _billing_method = d.pop("billing_method", UNSET)
        billing_method: OrganizationOutputBillingMethod | Unset
        if isinstance(_billing_method, Unset):
            billing_method = UNSET
        else:
            billing_method = OrganizationOutputBillingMethod(_billing_method)

        def _parse_blog_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        blog_enabled = _parse_blog_enabled(d.pop("blog_enabled", UNSET))

        def _parse_budgets_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        budgets_enabled = _parse_budgets_enabled(d.pop("budgets_enabled", UNSET))

        def _parse_can_customize_invoice_codes(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_customize_invoice_codes = _parse_can_customize_invoice_codes(
            d.pop("can_customize_invoice_codes", UNSET)
        )

        def _parse_can_manage_vat(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_manage_vat = _parse_can_manage_vat(d.pop("can_manage_vat", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))

        def _parse_client_groups_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        client_groups_enabled = _parse_client_groups_enabled(d.pop("client_groups_enabled", UNSET))

        def _parse_close_weeks_automatically(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        close_weeks_automatically = _parse_close_weeks_automatically(
            d.pop("close_weeks_automatically", UNSET)
        )

        def _parse_company_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_code = _parse_company_code(d.pop("company_code", UNSET))

        def _parse_contacts_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        contacts_enabled = _parse_contacts_enabled(d.pop("contacts_enabled", UNSET))

        def _parse_continous_credit_note_code(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        continous_credit_note_code = _parse_continous_credit_note_code(
            d.pop("continous_credit_note_code", UNSET)
        )

        def _parse_contractor_invoicing_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        contractor_invoicing_enabled = _parse_contractor_invoicing_enabled(
            d.pop("contractor_invoicing_enabled", UNSET)
        )

        def _parse_contractors_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        contractors_enabled = _parse_contractors_enabled(d.pop("contractors_enabled", UNSET))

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

        def _parse_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_currency_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_detail = _parse_currency_detail(d.pop("currency_detail", UNSET))

        def _parse_custom_fields_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        custom_fields_enabled = _parse_custom_fields_enabled(d.pop("custom_fields_enabled", UNSET))

        def _parse_custom_fields_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        custom_fields_limit = _parse_custom_fields_limit(d.pop("custom_fields_limit", UNSET))

        def _parse_days_invoices_past_due(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days_invoices_past_due = _parse_days_invoices_past_due(
            d.pop("days_invoices_past_due", UNSET)
        )

        def _parse_deduct_direct_subcontractors(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deduct_direct_subcontractors = _parse_deduct_direct_subcontractors(
            d.pop("deduct_direct_subcontractors", UNSET)
        )

        def _parse_deduct_holidays_from_overtime(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deduct_holidays_from_overtime = _parse_deduct_holidays_from_overtime(
            d.pop("deduct_holidays_from_overtime", UNSET)
        )

        def _parse_default_vacation_type(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_vacation_type = _parse_default_vacation_type(d.pop("default_vacation_type", UNSET))

        _default_week_start_day = d.pop("default_week_start_day", UNSET)
        default_week_start_day: OrganizationOutputDefaultWeekStartDay | Unset
        if isinstance(_default_week_start_day, Unset):
            default_week_start_day = UNSET
        else:
            default_week_start_day = OrganizationOutputDefaultWeekStartDay(_default_week_start_day)

        def _parse_deliverables_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deliverables_enabled = _parse_deliverables_enabled(d.pop("deliverables_enabled", UNSET))

        def _parse_departments_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        departments_enabled = _parse_departments_enabled(d.pop("departments_enabled", UNSET))

        def _parse_is_consolidated_invoice_items(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_consolidated_invoice_items = _parse_is_consolidated_invoice_items(
            d.pop("is_consolidated_invoice_items", UNSET)
        )

        def _parse_sync_period_progress_with_time_entry(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        sync_period_progress_with_time_entry = _parse_sync_period_progress_with_time_entry(
            d.pop("sync_period_progress_with_time_entry", UNSET)
        )

        def _parse_sync_project_dates_with_phases(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        sync_project_dates_with_phases = _parse_sync_project_dates_with_phases(
            d.pop("sync_project_dates_with_phases", UNSET)
        )

        def _parse_discount_future_timeoff_requests(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        discount_future_timeoff_requests = _parse_discount_future_timeoff_requests(
            d.pop("discount_future_timeoff_requests", UNSET)
        )

        def _parse_display_project_id(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        display_project_id = _parse_display_project_id(d.pop("display_project_id", UNSET))

        def _parse_enable_dynamic_weekly_hours_limit(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_dynamic_weekly_hours_limit = _parse_enable_dynamic_weekly_hours_limit(
            d.pop("enable_dynamic_weekly_hours_limit", UNSET)
        )

        def _parse_enable_invoice_prior_dating(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_invoice_prior_dating = _parse_enable_invoice_prior_dating(
            d.pop("enable_invoice_prior_dating", UNSET)
        )

        def _parse_exceptional_timeoff(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exceptional_timeoff = _parse_exceptional_timeoff(d.pop("exceptional_timeoff", UNSET))

        def _parse_expenses_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        expenses_enabled = _parse_expenses_enabled(d.pop("expenses_enabled", UNSET))

        def _parse_fees_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        fees_enabled = _parse_fees_enabled(d.pop("fees_enabled", UNSET))

        def _parse_ffne_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ffne_enabled = _parse_ffne_enabled(d.pop("ffne_enabled", UNSET))

        def _parse_files_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        files_enabled = _parse_files_enabled(d.pop("files_enabled", UNSET))

        def _parse_finance_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        finance_enabled = _parse_finance_enabled(d.pop("finance_enabled", UNSET))

        def _parse_fixed_cost_month_mode(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        fixed_cost_month_mode = _parse_fixed_cost_month_mode(d.pop("fixed_cost_month_mode", UNSET))

        def _parse_forecast_rules_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        forecast_rules_enabled = _parse_forecast_rules_enabled(
            d.pop("forecast_rules_enabled", UNSET)
        )

        def _parse_freelancers_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        freelancers_enabled = _parse_freelancers_enabled(d.pop("freelancers_enabled", UNSET))

        def _parse_has_support_enabled(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        has_support_enabled = _parse_has_support_enabled(d.pop("has_support_enabled", UNSET))

        def _parse_hours_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        hours_enabled = _parse_hours_enabled(d.pop("hours_enabled", UNSET))

        def _parse_hours_production_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        hours_production_enabled = _parse_hours_production_enabled(
            d.pop("hours_production_enabled", UNSET)
        )

        def _parse_insourcing_projections_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        insourcing_projections_enabled = _parse_insourcing_projections_enabled(
            d.pop("insourcing_projections_enabled", UNSET)
        )

        _interval = d.pop("interval", UNSET)
        interval: OrganizationOutputInterval | Unset
        if isinstance(_interval, Unset):
            interval = UNSET
        else:
            interval = OrganizationOutputInterval(_interval)

        def _parse_invoice_email_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_from = _parse_invoice_email_from(d.pop("invoice_email_from", UNSET))

        def _parse_invoice_email_from_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_from_display = _parse_invoice_email_from_display(
            d.pop("invoice_email_from_display", UNSET)
        )

        def _parse_invoice_followups_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        invoice_followups_enabled = _parse_invoice_followups_enabled(
            d.pop("invoice_followups_enabled", UNSET)
        )

        def _parse_invoice_increment_start(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice_increment_start = _parse_invoice_increment_start(
            d.pop("invoice_increment_start", UNSET)
        )

        def _parse_quote_increment_start(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        quote_increment_start = _parse_quote_increment_start(d.pop("quote_increment_start", UNSET))

        _invoice_order_by = d.pop("invoice_order_by", UNSET)
        invoice_order_by: OrganizationOutputInvoiceOrderBy | Unset
        if isinstance(_invoice_order_by, Unset):
            invoice_order_by = UNSET
        else:
            invoice_order_by = OrganizationOutputInvoiceOrderBy(_invoice_order_by)

        def _parse_invoice_sending_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        invoice_sending_enabled = _parse_invoice_sending_enabled(
            d.pop("invoice_sending_enabled", UNSET)
        )

        _invoice_separator = d.pop("invoice_separator", UNSET)
        invoice_separator: OrganizationOutputInvoiceSeparator | Unset
        if isinstance(_invoice_separator, Unset):
            invoice_separator = UNSET
        else:
            invoice_separator = OrganizationOutputInvoiceSeparator(_invoice_separator)

        def _parse_invoicing_compliance_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        invoicing_compliance_enabled = _parse_invoicing_compliance_enabled(
            d.pop("invoicing_compliance_enabled", UNSET)
        )

        def _parse_invoicing_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        invoicing_enabled = _parse_invoicing_enabled(d.pop("invoicing_enabled", UNSET))

        def _parse_is_active_subscription(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active_subscription = _parse_is_active_subscription(
            d.pop("is_active_subscription", UNSET)
        )

        def _parse_is_demo(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_demo = _parse_is_demo(d.pop("is_demo", UNSET))

        def _parse_is_trial(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_trial = _parse_is_trial(d.pop("is_trial", UNSET))

        def _parse_trial_end(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trial_end_type_0 = datetime.date.fromisoformat(data)

                return trial_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        trial_end = _parse_trial_end(d.pop("trial_end", UNSET))

        def _parse_trips_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        trips_enabled = _parse_trips_enabled(d.pop("trips_enabled", UNSET))

        def _parse_use_calculated_overtime(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_calculated_overtime = _parse_use_calculated_overtime(
            d.pop("use_calculated_overtime", UNSET)
        )

        def _parse_use_timelog_increments(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_timelog_increments = _parse_use_timelog_increments(
            d.pop("use_timelog_increments", UNSET)
        )

        def _parse_use_weekly_overtime(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_weekly_overtime = _parse_use_weekly_overtime(d.pop("use_weekly_overtime", UNSET))

        def _parse_validate_weeks_automatically(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        validate_weeks_automatically = _parse_validate_weeks_automatically(
            d.pop("validate_weeks_automatically", UNSET)
        )

        def _parse_validate_weeks_automatically_days_nb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        validate_weeks_automatically_days_nb = _parse_validate_weeks_automatically_days_nb(
            d.pop("validate_weeks_automatically_days_nb", UNSET)
        )

        def _parse_validation_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        validation_enabled = _parse_validation_enabled(d.pop("validation_enabled", UNSET))

        def _parse_view_as_permissions_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        view_as_permissions_enabled = _parse_view_as_permissions_enabled(
            d.pop("view_as_permissions_enabled", UNSET)
        )

        def _parse_week_structure_configs_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        week_structure_configs_enabled = _parse_week_structure_configs_enabled(
            d.pop("week_structure_configs_enabled", UNSET)
        )

        def _parse_with_unallocated_payroll(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        with_unallocated_payroll = _parse_with_unallocated_payroll(
            d.pop("with_unallocated_payroll", UNSET)
        )

        _fixed_cost_method = d.pop("fixed_cost_method", UNSET)
        fixed_cost_method: OrganizationOutputFixedCostMethod | Unset
        if isinstance(_fixed_cost_method, Unset):
            fixed_cost_method = UNSET
        else:
            fixed_cost_method = OrganizationOutputFixedCostMethod(_fixed_cost_method)

        def _parse_use_worklogs_for_payroll_cost(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_worklogs_for_payroll_cost = _parse_use_worklogs_for_payroll_cost(
            d.pop("use_worklogs_for_payroll_cost", UNSET)
        )

        def _parse_individualized_vat(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        individualized_vat = _parse_individualized_vat(d.pop("individualized_vat", UNSET))

        def _parse_has_chat_enabled(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        has_chat_enabled = _parse_has_chat_enabled(d.pop("has_chat_enabled", UNSET))

        def _parse_chargebee_customer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chargebee_customer_id = _parse_chargebee_customer_id(d.pop("chargebee_customer_id", UNSET))

        def _parse_team_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team_limit = _parse_team_limit(d.pop("team_limit", UNSET))

        def _parse_user_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        user_limit = _parse_user_limit(d.pop("user_limit", UNSET))

        def _parse_can_add_users(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        can_add_users = _parse_can_add_users(d.pop("can_add_users", UNSET))

        def _parse_seats_used(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seats_used = _parse_seats_used(d.pop("seats_used", UNSET))

        organization_output = cls(
            absolute_url=absolute_url,
            country=country,
            is_user_period_budget_sync_enabled=is_user_period_budget_sync_enabled,
            jobs_enabled=jobs_enabled,
            leads_enabled=leads_enabled,
            leads_revenue_enabled=leads_revenue_enabled,
            logo=logo,
            managed_contracts_enabled=managed_contracts_enabled,
            mandate_fees_enabled=mandate_fees_enabled,
            margin_focus=margin_focus,
            multi_client_billing_enabled=multi_client_billing_enabled,
            multi_tax_enabled=multi_tax_enabled,
            multi_user_hours_logging=multi_user_hours_logging,
            name=name,
            order_projects_by_code=order_projects_by_code,
            org_size=org_size,
            org_type=org_type,
            org_types=org_types,
            partial_balance_accumulation_enabled=partial_balance_accumulation_enabled,
            payroll_elements_enabled=payroll_elements_enabled,
            personnel_enabled=personnel_enabled,
            pk=pk,
            plan=plan,
            plan_code_format=plan_code_format,
            postal_code=postal_code,
            production_revenue_enabled=production_revenue_enabled,
            project_ordering=project_ordering,
            project_projected_internal_costs_method=project_projected_internal_costs_method,
            projections_enabled=projections_enabled,
            promo_code=promo_code,
            province=province,
            public_indices_enabled=public_indices_enabled,
            recuperation_enabled=recuperation_enabled,
            remote_work_enabled=remote_work_enabled,
            remove_canceled_invoices_from_revenue=remove_canceled_invoices_from_revenue,
            reports_enabled=reports_enabled,
            resource_planning_pct_mode=resource_planning_pct_mode,
            revenue_adjustment_enabled=revenue_adjustment_enabled,
            reviews_enabled=reviews_enabled,
            rtt_enabled=rtt_enabled,
            show_contractor_ibans=show_contractor_ibans,
            show_cost_exports=show_cost_exports,
            show_project_status=show_project_status,
            slug=slug,
            slugify=slugify,
            smtp_enabled=smtp_enabled,
            split_recuperation=split_recuperation,
            split_rtt=split_rtt,
            subcontractor_contract_item_planning=subcontractor_contract_item_planning,
            subcontractor_planning_enabled=subcontractor_planning_enabled,
            suppliers_enabled=suppliers_enabled,
            task_estimates_enabled=task_estimates_enabled,
            tasks_enabled=tasks_enabled,
            team_level_invoice_increment=team_level_invoice_increment,
            timeoff_balances_enabled=timeoff_balances_enabled,
            timeoff_drafts_enabled=timeoff_drafts_enabled,
            treatment_enabled=treatment_enabled,
            accounting_exports_enabled=accounting_exports_enabled,
            accounting_integrations_enabled=accounting_integrations_enabled,
            accounting_period=accounting_period,
            address=address,
            all_years_invoice_increment=all_years_invoice_increment,
            allow_invoice_edit_after_valid=allow_invoice_edit_after_valid,
            annex_revisions_enabled=annex_revisions_enabled,
            auditlog_enabled=auditlog_enabled,
            availability_analytics_enabled=availability_analytics_enabled,
            availability_enabled=availability_enabled,
            banks=banks,
            billable_calculation=billable_calculation,
            billing_method=billing_method,
            blog_enabled=blog_enabled,
            budgets_enabled=budgets_enabled,
            can_customize_invoice_codes=can_customize_invoice_codes,
            can_manage_vat=can_manage_vat,
            city=city,
            client_groups_enabled=client_groups_enabled,
            close_weeks_automatically=close_weeks_automatically,
            company_code=company_code,
            contacts_enabled=contacts_enabled,
            continous_credit_note_code=continous_credit_note_code,
            contractor_invoicing_enabled=contractor_invoicing_enabled,
            contractors_enabled=contractors_enabled,
            created_at=created_at,
            currency=currency,
            currency_detail=currency_detail,
            custom_fields_enabled=custom_fields_enabled,
            custom_fields_limit=custom_fields_limit,
            days_invoices_past_due=days_invoices_past_due,
            deduct_direct_subcontractors=deduct_direct_subcontractors,
            deduct_holidays_from_overtime=deduct_holidays_from_overtime,
            default_vacation_type=default_vacation_type,
            default_week_start_day=default_week_start_day,
            deliverables_enabled=deliverables_enabled,
            departments_enabled=departments_enabled,
            is_consolidated_invoice_items=is_consolidated_invoice_items,
            sync_period_progress_with_time_entry=sync_period_progress_with_time_entry,
            sync_project_dates_with_phases=sync_project_dates_with_phases,
            discount_future_timeoff_requests=discount_future_timeoff_requests,
            display_project_id=display_project_id,
            enable_dynamic_weekly_hours_limit=enable_dynamic_weekly_hours_limit,
            enable_invoice_prior_dating=enable_invoice_prior_dating,
            exceptional_timeoff=exceptional_timeoff,
            expenses_enabled=expenses_enabled,
            fees_enabled=fees_enabled,
            ffne_enabled=ffne_enabled,
            files_enabled=files_enabled,
            finance_enabled=finance_enabled,
            fixed_cost_month_mode=fixed_cost_month_mode,
            forecast_rules_enabled=forecast_rules_enabled,
            freelancers_enabled=freelancers_enabled,
            has_support_enabled=has_support_enabled,
            hours_enabled=hours_enabled,
            hours_production_enabled=hours_production_enabled,
            insourcing_projections_enabled=insourcing_projections_enabled,
            interval=interval,
            invoice_email_from=invoice_email_from,
            invoice_email_from_display=invoice_email_from_display,
            invoice_followups_enabled=invoice_followups_enabled,
            invoice_increment_start=invoice_increment_start,
            quote_increment_start=quote_increment_start,
            invoice_order_by=invoice_order_by,
            invoice_sending_enabled=invoice_sending_enabled,
            invoice_separator=invoice_separator,
            invoicing_compliance_enabled=invoicing_compliance_enabled,
            invoicing_enabled=invoicing_enabled,
            is_active_subscription=is_active_subscription,
            is_demo=is_demo,
            is_trial=is_trial,
            trial_end=trial_end,
            trips_enabled=trips_enabled,
            use_calculated_overtime=use_calculated_overtime,
            use_timelog_increments=use_timelog_increments,
            use_weekly_overtime=use_weekly_overtime,
            validate_weeks_automatically=validate_weeks_automatically,
            validate_weeks_automatically_days_nb=validate_weeks_automatically_days_nb,
            validation_enabled=validation_enabled,
            view_as_permissions_enabled=view_as_permissions_enabled,
            week_structure_configs_enabled=week_structure_configs_enabled,
            with_unallocated_payroll=with_unallocated_payroll,
            fixed_cost_method=fixed_cost_method,
            use_worklogs_for_payroll_cost=use_worklogs_for_payroll_cost,
            individualized_vat=individualized_vat,
            has_chat_enabled=has_chat_enabled,
            chargebee_customer_id=chargebee_customer_id,
            team_limit=team_limit,
            user_limit=user_limit,
            can_add_users=can_add_users,
            seats_used=seats_used,
        )

        organization_output.additional_properties = d
        return organization_output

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
