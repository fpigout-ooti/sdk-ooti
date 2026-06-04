from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_input_billing_method import ProjectInputBillingMethod
from ..models.project_input_billing_option import ProjectInputBillingOption
from ..models.project_input_budget_calculation_method import ProjectInputBudgetCalculationMethod
from ..models.project_input_country import ProjectInputCountry
from ..models.project_input_default_forecast_type import ProjectInputDefaultForecastType
from ..models.project_input_invoice_template import ProjectInputInvoiceTemplate
from ..models.project_input_language import ProjectInputLanguage
from ..models.project_input_project_type import ProjectInputProjectType
from ..models.project_input_public_index_source import ProjectInputPublicIndexSource
from ..models.project_input_revision_method import ProjectInputRevisionMethod
from ..models.project_input_status import ProjectInputStatus
from ..models.project_input_surface_unit import ProjectInputSurfaceUnit
from ..models.project_input_type_type_1 import ProjectInputTypeType1
from ..models.project_input_type_type_2_type_1 import ProjectInputTypeType2Type1
from ..models.project_input_type_type_3_type_1 import ProjectInputTypeType3Type1
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectInput")


@_attrs_define
class ProjectInput:
    """
    Attributes:
        account_number (None | str | Unset):
        advance_payment (float | None | Unset):
        advance_payment_pct (float | None | Unset):
        advanced_costs_enabled (bool | None | Unset):
        advanced_planning_enabled (bool | None | Unset):
        annex_fees (None | str | Unset):
        areas (list[int | None] | None | Unset):
        bank (int | None | Unset):
        billing_is_late (bool | None | Unset):
        billing_method (ProjectInputBillingMethod | Unset): * `current_progress` - Avancement actuel
            * `planned_amount` - Montant projeté
            * `manual_planned` - Montant prévu
        billing_option (ProjectInputBillingOption | Unset): * `9` - 7 jours
            * `13` - 8 jours
            * `11` - 10 jours
            * `8` - 15 jours
            * `14` - 21 jours
            * `1` - 30 jours
            * `12` - 40 jours
            * `2` - 45 jours
            * `10` - 50 jours
            * `3` - 60 jours
            * `4` - 75 jours
            * `5` - 90 jours
            * `6` - Fin du mois prochain
            * `7` - Paiement à réception
            * `15` - 45 jours, fin de mois
            * `16` - Fin du mois en cours
            * `17` - 30 jours fin de mois, le 10
            * `18` - 30 jours fin de mois
            * `19` - 30 jours, le 10
            * `20` - 1 an
            * `21` - Fin du mois + 45 jours
        billing_planned (bool | None | Unset):
        billing_team (int | None | Unset):
        board_price (None | str | Unset):
        budget_calculation_method (ProjectInputBudgetCalculationMethod | Unset): * `cost` - Coûts
            * `manual` - Manuel
            * `scheduling` - Planification des ressources
        budget_synced_with_resources (bool | None | Unset):
        business_title (None | str | Unset):
        case_number (None | str | Unset):
        city (None | str | Unset):
        client (int | None | Unset):
        client_address (None | str | Unset):
        client_company_name (None | str | Unset):
        client_currency (int | None | Unset):
        client_email (None | str | Unset):
        client_name (None | str | Unset):
        client_number (None | str | Unset):
        client_phone (None | str | Unset):
        construction_cost (float | None | Unset):
        contractor_invoicing_enabled (bool | None | Unset):
        cost_budgeted (float | None | Unset):
        cost_budgeted_external (float | None | Unset):
        cost_budgeted_internal (float | None | Unset):
        cost_budgeted_pct (None | str | Unset):
        cost_external_pct_budgeted (None | str | Unset):
        cost_internal_pct_budgeted (float | None | Unset):
        cost_per_surface_unit (float | None | Unset):
        costs_enabled (bool | None | Unset):
        costs_validated (bool | None | Unset):
        country (ProjectInputCountry | Unset): * `AF` - Afghanistan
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
        currency (int | None | Unset):
        date_signed (datetime.date | None | Unset):
        default_discount_pct (float | None | Unset):
        default_fee_pct (float | None | Unset):
        default_ffne_fee_pct (float | None | Unset):
        default_ffne_surface_price (None | str | Unset):
        default_forecast_type (ProjectInputDefaultForecastType | Unset): * `mirror_production` - copie du planning
            * `at_delivery` - À livraison
            * `custom` - Personnalisé
            * `custom_dynamic` - Personnalisé dynamique
            * `forecast_ruleset` - La règle de prévision est définie
        default_invoice_additional_text (None | str | Unset):
        default_invoice_additional_text_en (None | str | Unset):
        default_invoice_additional_text_fr (None | str | Unset):
        default_invoice_mission (None | str | Unset):
        default_invoice_mission_en (None | str | Unset):
        default_invoice_mission_fr (None | str | Unset):
        default_invoice_purchase_order (None | str | Unset):
        default_invoice_purchase_order_en (None | str | Unset):
        default_invoice_purchase_order_fr (None | str | Unset):
        default_styleguide (int | None | Unset):
        default_surface_price (None | str | Unset):
        deliverable_tax_rates_enabled (bool | None | Unset):
        deliverables_enabled (bool | None | Unset):
        departments_enabled (bool | None | Unset):
        description (None | str | Unset):
        dynamic_projections_enabled (bool | None | Unset):
        end_date (datetime.date | None | Unset):
        ends_in_future (None | str | Unset):
        fee_project_fees_base (None | str | Unset):
        fees_enabled (bool | None | Unset):
        fees_per_surface_unit (float | None | Unset):
        ffne_budget_margin (float | None | Unset):
        ffne_cost_is_invoiced (bool | None | Unset):
        ffne_fees_margin (float | None | Unset):
        ffne_is_validated (bool | None | Unset):
        ffne_other_margin (float | None | Unset):
        files_enabled (bool | None | Unset):
        followup_date (datetime.date | None | Unset):
        forecast_ruleset (int | None | Unset):
        has_alert (bool | None | Unset):
        has_ffne (bool | None | Unset):
        has_mockup (bool | None | Unset):
        has_prescriptions (bool | None | Unset):
        insource_margin (float | None | Unset):
        insource_team (int | None | Unset):
        insourcing_month_delay (int | None | Unset):
        insurance (float | None | Unset):
        insurance_enabled (bool | None | Unset):
        insurance_pct (float | None | Unset):
        intragroup_projects_enabled (bool | None | Unset):
        invoice_email_bcc (None | str | Unset):
        invoice_email_body (None | str | Unset):
        invoice_email_cc (None | str | Unset):
        invoice_email_from (None | str | Unset):
        invoice_email_subject (None | str | Unset):
        invoice_email_template (int | None | Unset):
        invoice_email_to (None | str | Unset):
        invoice_followup_template (int | None | Unset):
        invoice_font_size (int | None | Unset):
        invoice_name_from (None | str | Unset):
        invoice_planning_is_up_to_date (bool | None | Unset):
        invoice_prefix (None | str | Unset):
        invoice_template (ProjectInputInvoiceTemplate | Unset): * `incremental` - Incrémentale
            * `cumulative` - Cumulatif
            * `incremental_detail` - Incrémentiel Détaillé
            * `cumulative_detail` - Cumulatif Détaillé
            * `no_progress` - Sans avancement
            * `only_amount` - Sans avancement ni précédemment facturé
            * `billable_cumulative` - Facturé Cumulatif (beta)
            * `only_billable` - Montant seulement
            * `co_contractors` - Co-traitants
        invoicing_enabled (bool | None | Unset):
        invoicing_history_enabled (bool | None | Unset):
        invoicing_is_up_to_date (bool | None | Unset):
        invoicing_notes (None | str | Unset):
        is_aging (bool | None | Unset):
        is_archived (bool | None | Unset):
        is_floating_rate (bool | None | Unset):
        is_insourced (bool | None | Unset):
        is_manual_probability (bool | None | Unset):
        is_refused (bool | None | Unset):
        is_updating (bool | None | Unset):
        language (ProjectInputLanguage | Unset): * `fr` - Français
            * `en` - Anglais
            * `it` - Italien
            * `es` - Espagnol
            * `pt` - Portugais
            * `nl` - Hollandais
            * `de` - Allemand
            * `pt-BR` - Portuguese (Brazil)
        last_action_date (datetime.date | None | Unset):
        latitude (float | None | Unset):
        longitude (float | None | Unset):
        mandate_fees_enabled (bool | None | Unset):
        margin_budgeted (float | None | Unset):
        margin_budgeted_pct (None | str | Unset):
        master (int | None | Unset):
        multi_payers_enabled (bool | None | Unset):
        new_advance_coefficient (bool | None | Unset):
        notes (None | str | Unset):
        num_visits (int | None | Unset):
        order (int | None | Unset):
        orgusers (None | str | Unset):
        outsourcing_enabled (bool | None | Unset):
        pct_doc_pricing_enabled (bool | None | Unset):
        phases (list[int | None] | None | Unset):
        phases_locked (bool | None | Unset):
        photo (None | str | Unset):
        plan_code_format (None | str | Unset):
        plan_mockup_independently (bool | None | Unset):
        planning_enabled (bool | None | Unset):
        postal_code (None | str | Unset):
        probability (float | None | Unset):
        production_discount (float | None | Unset):
        progress (float | None | Unset):
        progress_validation_enabled (bool | None | Unset):
        project_tags (list[int | None] | None | Unset):
        project_title (None | str | Unset):
        project_type (ProjectInputProjectType | Unset): * `residential` - Architecture résidentielle
            * `refurbishment` - Remise à neuf
            * `cultural` - Architecture culturelle
            * `commercial` - Commerces & Bureaux
            * `hospitality` - Architecture d'accueil
            * `public` - Architecture publique
            * `healthcare` - Architecture de la santé
            * `educational` - Architecture pédagogique
            * `sport` - Architecture sportive
            * `religious` - Architecture religieuse
            * `industrial` - Industriel & Infrastructures
            * `urbanism` - Paysage & Urbanisme
        project_users (list[int | None] | None | Unset):
        project_zone_fees_base (float | None | Unset):
        project_zone_fees_contract (float | None | Unset):
        proposal_currency_rate (float | None | Unset):
        proposal_date (datetime.date | None | Unset):
        public_index_date (datetime.date | None | Unset):
        public_index_source (ProjectInputPublicIndexSource | Unset): * `manual` - Manuel
            * `ing` - ING
        public_index_value (float | None | Unset):
        public_indices_enabled (bool | None | Unset):
        refused_notes (None | str | Unset):
        remove_advance_from_phases (bool | None | Unset):
        rendering_price (None | str | Unset):
        resources_synced_with_budget (bool | None | Unset):
        revenue_planning_enabled (bool | None | Unset):
        revision_factor1 (float | None | Unset):
        revision_factor2 (float | None | Unset):
        revision_method (ProjectInputRevisionMethod | Unset): * `total` - Total
            * `deduct_subcontracts` - Déduire les sous-traitants
            * `total_without_sub` - Total sans révisions sous-traitantes
        revision_precision (float | None | Unset):
        revision_round_up (bool | None | Unset):
        round_phase_fees (bool | None | Unset):
        sage_id (None | str | Unset):
        sales_account (int | None | Unset):
        scheduling_enabled (bool | None | Unset):
        show_client_vat_id (bool | None | Unset):
        signed (bool | None | Unset):
        slug (None | str | Unset):
        smtp_setting (int | None | Unset):
        stage (int | None | Unset):
        start_date (datetime.date | None | Unset):
        starts_in_future (None | str | Unset):
        status (ProjectInputStatus | Unset): * `prospect` - Prospect
            * `refused` - Refusé
            * `commercial` - Commercial
            * `signed` - Signé
            * `hold` - En attente
            * `completed` - Terminé
            * `paid` - Payé
            * `litigious` - Litigieux
            * `archived` - Archivé
        surface_area (float | None | Unset):
        surface_unit (ProjectInputSurfaceUnit | Unset): * `m` - Mètres carrés
            * `ft` - Pieds carrés
        sync_billing_pct_with_invoicing (bool | None | Unset):
        tasks_enabled (bool | None | Unset):
        tax_account (int | None | Unset):
        tax_code (list[int | None] | None | Unset):
        tax_enabled (bool | None | Unset):
        tax_rate (float | None | Unset):
        team (int | None | Unset):
        time_in_days (bool | None | Unset):
        timeline_dates_validated (bool | None | Unset):
        total_fees (float | None | Unset):
        total_fees_ref (float | None | Unset):
        trn (None | str | Unset):
        type_ (None | ProjectInputTypeType1 | ProjectInputTypeType2Type1 | ProjectInputTypeType3Type1 | Unset): * `new`
            - Nouveau
            * `renovation` - Rénovation
            * `extension` - Extension
        use_client_codes (bool | None | Unset):
        use_phase_codes (bool | None | Unset):
        user_planning_enabled (bool | None | Unset):
        user_scheduling_enabled (bool | None | Unset):
        zones_enabled (bool | None | Unset):
        zones_fees_enabled (bool | None | Unset):
    """

    account_number: None | str | Unset = UNSET
    advance_payment: float | None | Unset = UNSET
    advance_payment_pct: float | None | Unset = UNSET
    advanced_costs_enabled: bool | None | Unset = UNSET
    advanced_planning_enabled: bool | None | Unset = UNSET
    annex_fees: None | str | Unset = UNSET
    areas: list[int | None] | None | Unset = UNSET
    bank: int | None | Unset = UNSET
    billing_is_late: bool | None | Unset = UNSET
    billing_method: ProjectInputBillingMethod | Unset = UNSET
    billing_option: ProjectInputBillingOption | Unset = UNSET
    billing_planned: bool | None | Unset = UNSET
    billing_team: int | None | Unset = UNSET
    board_price: None | str | Unset = UNSET
    budget_calculation_method: ProjectInputBudgetCalculationMethod | Unset = UNSET
    budget_synced_with_resources: bool | None | Unset = UNSET
    business_title: None | str | Unset = UNSET
    case_number: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    client: int | None | Unset = UNSET
    client_address: None | str | Unset = UNSET
    client_company_name: None | str | Unset = UNSET
    client_currency: int | None | Unset = UNSET
    client_email: None | str | Unset = UNSET
    client_name: None | str | Unset = UNSET
    client_number: None | str | Unset = UNSET
    client_phone: None | str | Unset = UNSET
    construction_cost: float | None | Unset = UNSET
    contractor_invoicing_enabled: bool | None | Unset = UNSET
    cost_budgeted: float | None | Unset = UNSET
    cost_budgeted_external: float | None | Unset = UNSET
    cost_budgeted_internal: float | None | Unset = UNSET
    cost_budgeted_pct: None | str | Unset = UNSET
    cost_external_pct_budgeted: None | str | Unset = UNSET
    cost_internal_pct_budgeted: float | None | Unset = UNSET
    cost_per_surface_unit: float | None | Unset = UNSET
    costs_enabled: bool | None | Unset = UNSET
    costs_validated: bool | None | Unset = UNSET
    country: ProjectInputCountry | Unset = UNSET
    currency: int | None | Unset = UNSET
    date_signed: datetime.date | None | Unset = UNSET
    default_discount_pct: float | None | Unset = UNSET
    default_fee_pct: float | None | Unset = UNSET
    default_ffne_fee_pct: float | None | Unset = UNSET
    default_ffne_surface_price: None | str | Unset = UNSET
    default_forecast_type: ProjectInputDefaultForecastType | Unset = UNSET
    default_invoice_additional_text: None | str | Unset = UNSET
    default_invoice_additional_text_en: None | str | Unset = UNSET
    default_invoice_additional_text_fr: None | str | Unset = UNSET
    default_invoice_mission: None | str | Unset = UNSET
    default_invoice_mission_en: None | str | Unset = UNSET
    default_invoice_mission_fr: None | str | Unset = UNSET
    default_invoice_purchase_order: None | str | Unset = UNSET
    default_invoice_purchase_order_en: None | str | Unset = UNSET
    default_invoice_purchase_order_fr: None | str | Unset = UNSET
    default_styleguide: int | None | Unset = UNSET
    default_surface_price: None | str | Unset = UNSET
    deliverable_tax_rates_enabled: bool | None | Unset = UNSET
    deliverables_enabled: bool | None | Unset = UNSET
    departments_enabled: bool | None | Unset = UNSET
    description: None | str | Unset = UNSET
    dynamic_projections_enabled: bool | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    ends_in_future: None | str | Unset = UNSET
    fee_project_fees_base: None | str | Unset = UNSET
    fees_enabled: bool | None | Unset = UNSET
    fees_per_surface_unit: float | None | Unset = UNSET
    ffne_budget_margin: float | None | Unset = UNSET
    ffne_cost_is_invoiced: bool | None | Unset = UNSET
    ffne_fees_margin: float | None | Unset = UNSET
    ffne_is_validated: bool | None | Unset = UNSET
    ffne_other_margin: float | None | Unset = UNSET
    files_enabled: bool | None | Unset = UNSET
    followup_date: datetime.date | None | Unset = UNSET
    forecast_ruleset: int | None | Unset = UNSET
    has_alert: bool | None | Unset = UNSET
    has_ffne: bool | None | Unset = UNSET
    has_mockup: bool | None | Unset = UNSET
    has_prescriptions: bool | None | Unset = UNSET
    insource_margin: float | None | Unset = UNSET
    insource_team: int | None | Unset = UNSET
    insourcing_month_delay: int | None | Unset = UNSET
    insurance: float | None | Unset = UNSET
    insurance_enabled: bool | None | Unset = UNSET
    insurance_pct: float | None | Unset = UNSET
    intragroup_projects_enabled: bool | None | Unset = UNSET
    invoice_email_bcc: None | str | Unset = UNSET
    invoice_email_body: None | str | Unset = UNSET
    invoice_email_cc: None | str | Unset = UNSET
    invoice_email_from: None | str | Unset = UNSET
    invoice_email_subject: None | str | Unset = UNSET
    invoice_email_template: int | None | Unset = UNSET
    invoice_email_to: None | str | Unset = UNSET
    invoice_followup_template: int | None | Unset = UNSET
    invoice_font_size: int | None | Unset = UNSET
    invoice_name_from: None | str | Unset = UNSET
    invoice_planning_is_up_to_date: bool | None | Unset = UNSET
    invoice_prefix: None | str | Unset = UNSET
    invoice_template: ProjectInputInvoiceTemplate | Unset = UNSET
    invoicing_enabled: bool | None | Unset = UNSET
    invoicing_history_enabled: bool | None | Unset = UNSET
    invoicing_is_up_to_date: bool | None | Unset = UNSET
    invoicing_notes: None | str | Unset = UNSET
    is_aging: bool | None | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    is_floating_rate: bool | None | Unset = UNSET
    is_insourced: bool | None | Unset = UNSET
    is_manual_probability: bool | None | Unset = UNSET
    is_refused: bool | None | Unset = UNSET
    is_updating: bool | None | Unset = UNSET
    language: ProjectInputLanguage | Unset = UNSET
    last_action_date: datetime.date | None | Unset = UNSET
    latitude: float | None | Unset = UNSET
    longitude: float | None | Unset = UNSET
    mandate_fees_enabled: bool | None | Unset = UNSET
    margin_budgeted: float | None | Unset = UNSET
    margin_budgeted_pct: None | str | Unset = UNSET
    master: int | None | Unset = UNSET
    multi_payers_enabled: bool | None | Unset = UNSET
    new_advance_coefficient: bool | None | Unset = UNSET
    notes: None | str | Unset = UNSET
    num_visits: int | None | Unset = UNSET
    order: int | None | Unset = UNSET
    orgusers: None | str | Unset = UNSET
    outsourcing_enabled: bool | None | Unset = UNSET
    pct_doc_pricing_enabled: bool | None | Unset = UNSET
    phases: list[int | None] | None | Unset = UNSET
    phases_locked: bool | None | Unset = UNSET
    photo: None | str | Unset = UNSET
    plan_code_format: None | str | Unset = UNSET
    plan_mockup_independently: bool | None | Unset = UNSET
    planning_enabled: bool | None | Unset = UNSET
    postal_code: None | str | Unset = UNSET
    probability: float | None | Unset = UNSET
    production_discount: float | None | Unset = UNSET
    progress: float | None | Unset = UNSET
    progress_validation_enabled: bool | None | Unset = UNSET
    project_tags: list[int | None] | None | Unset = UNSET
    project_title: None | str | Unset = UNSET
    project_type: ProjectInputProjectType | Unset = UNSET
    project_users: list[int | None] | None | Unset = UNSET
    project_zone_fees_base: float | None | Unset = UNSET
    project_zone_fees_contract: float | None | Unset = UNSET
    proposal_currency_rate: float | None | Unset = UNSET
    proposal_date: datetime.date | None | Unset = UNSET
    public_index_date: datetime.date | None | Unset = UNSET
    public_index_source: ProjectInputPublicIndexSource | Unset = UNSET
    public_index_value: float | None | Unset = UNSET
    public_indices_enabled: bool | None | Unset = UNSET
    refused_notes: None | str | Unset = UNSET
    remove_advance_from_phases: bool | None | Unset = UNSET
    rendering_price: None | str | Unset = UNSET
    resources_synced_with_budget: bool | None | Unset = UNSET
    revenue_planning_enabled: bool | None | Unset = UNSET
    revision_factor1: float | None | Unset = UNSET
    revision_factor2: float | None | Unset = UNSET
    revision_method: ProjectInputRevisionMethod | Unset = UNSET
    revision_precision: float | None | Unset = UNSET
    revision_round_up: bool | None | Unset = UNSET
    round_phase_fees: bool | None | Unset = UNSET
    sage_id: None | str | Unset = UNSET
    sales_account: int | None | Unset = UNSET
    scheduling_enabled: bool | None | Unset = UNSET
    show_client_vat_id: bool | None | Unset = UNSET
    signed: bool | None | Unset = UNSET
    slug: None | str | Unset = UNSET
    smtp_setting: int | None | Unset = UNSET
    stage: int | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    starts_in_future: None | str | Unset = UNSET
    status: ProjectInputStatus | Unset = UNSET
    surface_area: float | None | Unset = UNSET
    surface_unit: ProjectInputSurfaceUnit | Unset = UNSET
    sync_billing_pct_with_invoicing: bool | None | Unset = UNSET
    tasks_enabled: bool | None | Unset = UNSET
    tax_account: int | None | Unset = UNSET
    tax_code: list[int | None] | None | Unset = UNSET
    tax_enabled: bool | None | Unset = UNSET
    tax_rate: float | None | Unset = UNSET
    team: int | None | Unset = UNSET
    time_in_days: bool | None | Unset = UNSET
    timeline_dates_validated: bool | None | Unset = UNSET
    total_fees: float | None | Unset = UNSET
    total_fees_ref: float | None | Unset = UNSET
    trn: None | str | Unset = UNSET
    type_: (
        None
        | ProjectInputTypeType1
        | ProjectInputTypeType2Type1
        | ProjectInputTypeType3Type1
        | Unset
    ) = UNSET
    use_client_codes: bool | None | Unset = UNSET
    use_phase_codes: bool | None | Unset = UNSET
    user_planning_enabled: bool | None | Unset = UNSET
    user_scheduling_enabled: bool | None | Unset = UNSET
    zones_enabled: bool | None | Unset = UNSET
    zones_fees_enabled: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number: None | str | Unset
        if isinstance(self.account_number, Unset):
            account_number = UNSET
        else:
            account_number = self.account_number

        advance_payment: float | None | Unset
        if isinstance(self.advance_payment, Unset):
            advance_payment = UNSET
        else:
            advance_payment = self.advance_payment

        advance_payment_pct: float | None | Unset
        if isinstance(self.advance_payment_pct, Unset):
            advance_payment_pct = UNSET
        else:
            advance_payment_pct = self.advance_payment_pct

        advanced_costs_enabled: bool | None | Unset
        if isinstance(self.advanced_costs_enabled, Unset):
            advanced_costs_enabled = UNSET
        else:
            advanced_costs_enabled = self.advanced_costs_enabled

        advanced_planning_enabled: bool | None | Unset
        if isinstance(self.advanced_planning_enabled, Unset):
            advanced_planning_enabled = UNSET
        else:
            advanced_planning_enabled = self.advanced_planning_enabled

        annex_fees: None | str | Unset
        if isinstance(self.annex_fees, Unset):
            annex_fees = UNSET
        else:
            annex_fees = self.annex_fees

        areas: list[int | None] | None | Unset
        if isinstance(self.areas, Unset):
            areas = UNSET
        elif isinstance(self.areas, list):
            areas = []
            for areas_type_0_item_data in self.areas:
                areas_type_0_item: int | None
                areas_type_0_item = areas_type_0_item_data
                areas.append(areas_type_0_item)

        else:
            areas = self.areas

        bank: int | None | Unset
        if isinstance(self.bank, Unset):
            bank = UNSET
        else:
            bank = self.bank

        billing_is_late: bool | None | Unset
        if isinstance(self.billing_is_late, Unset):
            billing_is_late = UNSET
        else:
            billing_is_late = self.billing_is_late

        billing_method: str | Unset = UNSET
        if not isinstance(self.billing_method, Unset):
            billing_method = self.billing_method.value

        billing_option: int | Unset = UNSET
        if not isinstance(self.billing_option, Unset):
            billing_option = self.billing_option.value

        billing_planned: bool | None | Unset
        if isinstance(self.billing_planned, Unset):
            billing_planned = UNSET
        else:
            billing_planned = self.billing_planned

        billing_team: int | None | Unset
        if isinstance(self.billing_team, Unset):
            billing_team = UNSET
        else:
            billing_team = self.billing_team

        board_price: None | str | Unset
        if isinstance(self.board_price, Unset):
            board_price = UNSET
        else:
            board_price = self.board_price

        budget_calculation_method: str | Unset = UNSET
        if not isinstance(self.budget_calculation_method, Unset):
            budget_calculation_method = self.budget_calculation_method.value

        budget_synced_with_resources: bool | None | Unset
        if isinstance(self.budget_synced_with_resources, Unset):
            budget_synced_with_resources = UNSET
        else:
            budget_synced_with_resources = self.budget_synced_with_resources

        business_title: None | str | Unset
        if isinstance(self.business_title, Unset):
            business_title = UNSET
        else:
            business_title = self.business_title

        case_number: None | str | Unset
        if isinstance(self.case_number, Unset):
            case_number = UNSET
        else:
            case_number = self.case_number

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        client: int | None | Unset
        if isinstance(self.client, Unset):
            client = UNSET
        else:
            client = self.client

        client_address: None | str | Unset
        if isinstance(self.client_address, Unset):
            client_address = UNSET
        else:
            client_address = self.client_address

        client_company_name: None | str | Unset
        if isinstance(self.client_company_name, Unset):
            client_company_name = UNSET
        else:
            client_company_name = self.client_company_name

        client_currency: int | None | Unset
        if isinstance(self.client_currency, Unset):
            client_currency = UNSET
        else:
            client_currency = self.client_currency

        client_email: None | str | Unset
        if isinstance(self.client_email, Unset):
            client_email = UNSET
        else:
            client_email = self.client_email

        client_name: None | str | Unset
        if isinstance(self.client_name, Unset):
            client_name = UNSET
        else:
            client_name = self.client_name

        client_number: None | str | Unset
        if isinstance(self.client_number, Unset):
            client_number = UNSET
        else:
            client_number = self.client_number

        client_phone: None | str | Unset
        if isinstance(self.client_phone, Unset):
            client_phone = UNSET
        else:
            client_phone = self.client_phone

        construction_cost: float | None | Unset
        if isinstance(self.construction_cost, Unset):
            construction_cost = UNSET
        else:
            construction_cost = self.construction_cost

        contractor_invoicing_enabled: bool | None | Unset
        if isinstance(self.contractor_invoicing_enabled, Unset):
            contractor_invoicing_enabled = UNSET
        else:
            contractor_invoicing_enabled = self.contractor_invoicing_enabled

        cost_budgeted: float | None | Unset
        if isinstance(self.cost_budgeted, Unset):
            cost_budgeted = UNSET
        else:
            cost_budgeted = self.cost_budgeted

        cost_budgeted_external: float | None | Unset
        if isinstance(self.cost_budgeted_external, Unset):
            cost_budgeted_external = UNSET
        else:
            cost_budgeted_external = self.cost_budgeted_external

        cost_budgeted_internal: float | None | Unset
        if isinstance(self.cost_budgeted_internal, Unset):
            cost_budgeted_internal = UNSET
        else:
            cost_budgeted_internal = self.cost_budgeted_internal

        cost_budgeted_pct: None | str | Unset
        if isinstance(self.cost_budgeted_pct, Unset):
            cost_budgeted_pct = UNSET
        else:
            cost_budgeted_pct = self.cost_budgeted_pct

        cost_external_pct_budgeted: None | str | Unset
        if isinstance(self.cost_external_pct_budgeted, Unset):
            cost_external_pct_budgeted = UNSET
        else:
            cost_external_pct_budgeted = self.cost_external_pct_budgeted

        cost_internal_pct_budgeted: float | None | Unset
        if isinstance(self.cost_internal_pct_budgeted, Unset):
            cost_internal_pct_budgeted = UNSET
        else:
            cost_internal_pct_budgeted = self.cost_internal_pct_budgeted

        cost_per_surface_unit: float | None | Unset
        if isinstance(self.cost_per_surface_unit, Unset):
            cost_per_surface_unit = UNSET
        else:
            cost_per_surface_unit = self.cost_per_surface_unit

        costs_enabled: bool | None | Unset
        if isinstance(self.costs_enabled, Unset):
            costs_enabled = UNSET
        else:
            costs_enabled = self.costs_enabled

        costs_validated: bool | None | Unset
        if isinstance(self.costs_validated, Unset):
            costs_validated = UNSET
        else:
            costs_validated = self.costs_validated

        country: str | Unset = UNSET
        if not isinstance(self.country, Unset):
            country = self.country.value

        currency: int | None | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        date_signed: None | str | Unset
        if isinstance(self.date_signed, Unset):
            date_signed = UNSET
        elif isinstance(self.date_signed, datetime.date):
            date_signed = self.date_signed.isoformat()
        else:
            date_signed = self.date_signed

        default_discount_pct: float | None | Unset
        if isinstance(self.default_discount_pct, Unset):
            default_discount_pct = UNSET
        else:
            default_discount_pct = self.default_discount_pct

        default_fee_pct: float | None | Unset
        if isinstance(self.default_fee_pct, Unset):
            default_fee_pct = UNSET
        else:
            default_fee_pct = self.default_fee_pct

        default_ffne_fee_pct: float | None | Unset
        if isinstance(self.default_ffne_fee_pct, Unset):
            default_ffne_fee_pct = UNSET
        else:
            default_ffne_fee_pct = self.default_ffne_fee_pct

        default_ffne_surface_price: None | str | Unset
        if isinstance(self.default_ffne_surface_price, Unset):
            default_ffne_surface_price = UNSET
        else:
            default_ffne_surface_price = self.default_ffne_surface_price

        default_forecast_type: str | Unset = UNSET
        if not isinstance(self.default_forecast_type, Unset):
            default_forecast_type = self.default_forecast_type.value

        default_invoice_additional_text: None | str | Unset
        if isinstance(self.default_invoice_additional_text, Unset):
            default_invoice_additional_text = UNSET
        else:
            default_invoice_additional_text = self.default_invoice_additional_text

        default_invoice_additional_text_en: None | str | Unset
        if isinstance(self.default_invoice_additional_text_en, Unset):
            default_invoice_additional_text_en = UNSET
        else:
            default_invoice_additional_text_en = self.default_invoice_additional_text_en

        default_invoice_additional_text_fr: None | str | Unset
        if isinstance(self.default_invoice_additional_text_fr, Unset):
            default_invoice_additional_text_fr = UNSET
        else:
            default_invoice_additional_text_fr = self.default_invoice_additional_text_fr

        default_invoice_mission: None | str | Unset
        if isinstance(self.default_invoice_mission, Unset):
            default_invoice_mission = UNSET
        else:
            default_invoice_mission = self.default_invoice_mission

        default_invoice_mission_en: None | str | Unset
        if isinstance(self.default_invoice_mission_en, Unset):
            default_invoice_mission_en = UNSET
        else:
            default_invoice_mission_en = self.default_invoice_mission_en

        default_invoice_mission_fr: None | str | Unset
        if isinstance(self.default_invoice_mission_fr, Unset):
            default_invoice_mission_fr = UNSET
        else:
            default_invoice_mission_fr = self.default_invoice_mission_fr

        default_invoice_purchase_order: None | str | Unset
        if isinstance(self.default_invoice_purchase_order, Unset):
            default_invoice_purchase_order = UNSET
        else:
            default_invoice_purchase_order = self.default_invoice_purchase_order

        default_invoice_purchase_order_en: None | str | Unset
        if isinstance(self.default_invoice_purchase_order_en, Unset):
            default_invoice_purchase_order_en = UNSET
        else:
            default_invoice_purchase_order_en = self.default_invoice_purchase_order_en

        default_invoice_purchase_order_fr: None | str | Unset
        if isinstance(self.default_invoice_purchase_order_fr, Unset):
            default_invoice_purchase_order_fr = UNSET
        else:
            default_invoice_purchase_order_fr = self.default_invoice_purchase_order_fr

        default_styleguide: int | None | Unset
        if isinstance(self.default_styleguide, Unset):
            default_styleguide = UNSET
        else:
            default_styleguide = self.default_styleguide

        default_surface_price: None | str | Unset
        if isinstance(self.default_surface_price, Unset):
            default_surface_price = UNSET
        else:
            default_surface_price = self.default_surface_price

        deliverable_tax_rates_enabled: bool | None | Unset
        if isinstance(self.deliverable_tax_rates_enabled, Unset):
            deliverable_tax_rates_enabled = UNSET
        else:
            deliverable_tax_rates_enabled = self.deliverable_tax_rates_enabled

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

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        dynamic_projections_enabled: bool | None | Unset
        if isinstance(self.dynamic_projections_enabled, Unset):
            dynamic_projections_enabled = UNSET
        else:
            dynamic_projections_enabled = self.dynamic_projections_enabled

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        ends_in_future: None | str | Unset
        if isinstance(self.ends_in_future, Unset):
            ends_in_future = UNSET
        else:
            ends_in_future = self.ends_in_future

        fee_project_fees_base: None | str | Unset
        if isinstance(self.fee_project_fees_base, Unset):
            fee_project_fees_base = UNSET
        else:
            fee_project_fees_base = self.fee_project_fees_base

        fees_enabled: bool | None | Unset
        if isinstance(self.fees_enabled, Unset):
            fees_enabled = UNSET
        else:
            fees_enabled = self.fees_enabled

        fees_per_surface_unit: float | None | Unset
        if isinstance(self.fees_per_surface_unit, Unset):
            fees_per_surface_unit = UNSET
        else:
            fees_per_surface_unit = self.fees_per_surface_unit

        ffne_budget_margin: float | None | Unset
        if isinstance(self.ffne_budget_margin, Unset):
            ffne_budget_margin = UNSET
        else:
            ffne_budget_margin = self.ffne_budget_margin

        ffne_cost_is_invoiced: bool | None | Unset
        if isinstance(self.ffne_cost_is_invoiced, Unset):
            ffne_cost_is_invoiced = UNSET
        else:
            ffne_cost_is_invoiced = self.ffne_cost_is_invoiced

        ffne_fees_margin: float | None | Unset
        if isinstance(self.ffne_fees_margin, Unset):
            ffne_fees_margin = UNSET
        else:
            ffne_fees_margin = self.ffne_fees_margin

        ffne_is_validated: bool | None | Unset
        if isinstance(self.ffne_is_validated, Unset):
            ffne_is_validated = UNSET
        else:
            ffne_is_validated = self.ffne_is_validated

        ffne_other_margin: float | None | Unset
        if isinstance(self.ffne_other_margin, Unset):
            ffne_other_margin = UNSET
        else:
            ffne_other_margin = self.ffne_other_margin

        files_enabled: bool | None | Unset
        if isinstance(self.files_enabled, Unset):
            files_enabled = UNSET
        else:
            files_enabled = self.files_enabled

        followup_date: None | str | Unset
        if isinstance(self.followup_date, Unset):
            followup_date = UNSET
        elif isinstance(self.followup_date, datetime.date):
            followup_date = self.followup_date.isoformat()
        else:
            followup_date = self.followup_date

        forecast_ruleset: int | None | Unset
        if isinstance(self.forecast_ruleset, Unset):
            forecast_ruleset = UNSET
        else:
            forecast_ruleset = self.forecast_ruleset

        has_alert: bool | None | Unset
        if isinstance(self.has_alert, Unset):
            has_alert = UNSET
        else:
            has_alert = self.has_alert

        has_ffne: bool | None | Unset
        if isinstance(self.has_ffne, Unset):
            has_ffne = UNSET
        else:
            has_ffne = self.has_ffne

        has_mockup: bool | None | Unset
        if isinstance(self.has_mockup, Unset):
            has_mockup = UNSET
        else:
            has_mockup = self.has_mockup

        has_prescriptions: bool | None | Unset
        if isinstance(self.has_prescriptions, Unset):
            has_prescriptions = UNSET
        else:
            has_prescriptions = self.has_prescriptions

        insource_margin: float | None | Unset
        if isinstance(self.insource_margin, Unset):
            insource_margin = UNSET
        else:
            insource_margin = self.insource_margin

        insource_team: int | None | Unset
        if isinstance(self.insource_team, Unset):
            insource_team = UNSET
        else:
            insource_team = self.insource_team

        insourcing_month_delay: int | None | Unset
        if isinstance(self.insourcing_month_delay, Unset):
            insourcing_month_delay = UNSET
        else:
            insourcing_month_delay = self.insourcing_month_delay

        insurance: float | None | Unset
        if isinstance(self.insurance, Unset):
            insurance = UNSET
        else:
            insurance = self.insurance

        insurance_enabled: bool | None | Unset
        if isinstance(self.insurance_enabled, Unset):
            insurance_enabled = UNSET
        else:
            insurance_enabled = self.insurance_enabled

        insurance_pct: float | None | Unset
        if isinstance(self.insurance_pct, Unset):
            insurance_pct = UNSET
        else:
            insurance_pct = self.insurance_pct

        intragroup_projects_enabled: bool | None | Unset
        if isinstance(self.intragroup_projects_enabled, Unset):
            intragroup_projects_enabled = UNSET
        else:
            intragroup_projects_enabled = self.intragroup_projects_enabled

        invoice_email_bcc: None | str | Unset
        if isinstance(self.invoice_email_bcc, Unset):
            invoice_email_bcc = UNSET
        else:
            invoice_email_bcc = self.invoice_email_bcc

        invoice_email_body: None | str | Unset
        if isinstance(self.invoice_email_body, Unset):
            invoice_email_body = UNSET
        else:
            invoice_email_body = self.invoice_email_body

        invoice_email_cc: None | str | Unset
        if isinstance(self.invoice_email_cc, Unset):
            invoice_email_cc = UNSET
        else:
            invoice_email_cc = self.invoice_email_cc

        invoice_email_from: None | str | Unset
        if isinstance(self.invoice_email_from, Unset):
            invoice_email_from = UNSET
        else:
            invoice_email_from = self.invoice_email_from

        invoice_email_subject: None | str | Unset
        if isinstance(self.invoice_email_subject, Unset):
            invoice_email_subject = UNSET
        else:
            invoice_email_subject = self.invoice_email_subject

        invoice_email_template: int | None | Unset
        if isinstance(self.invoice_email_template, Unset):
            invoice_email_template = UNSET
        else:
            invoice_email_template = self.invoice_email_template

        invoice_email_to: None | str | Unset
        if isinstance(self.invoice_email_to, Unset):
            invoice_email_to = UNSET
        else:
            invoice_email_to = self.invoice_email_to

        invoice_followup_template: int | None | Unset
        if isinstance(self.invoice_followup_template, Unset):
            invoice_followup_template = UNSET
        else:
            invoice_followup_template = self.invoice_followup_template

        invoice_font_size: int | None | Unset
        if isinstance(self.invoice_font_size, Unset):
            invoice_font_size = UNSET
        else:
            invoice_font_size = self.invoice_font_size

        invoice_name_from: None | str | Unset
        if isinstance(self.invoice_name_from, Unset):
            invoice_name_from = UNSET
        else:
            invoice_name_from = self.invoice_name_from

        invoice_planning_is_up_to_date: bool | None | Unset
        if isinstance(self.invoice_planning_is_up_to_date, Unset):
            invoice_planning_is_up_to_date = UNSET
        else:
            invoice_planning_is_up_to_date = self.invoice_planning_is_up_to_date

        invoice_prefix: None | str | Unset
        if isinstance(self.invoice_prefix, Unset):
            invoice_prefix = UNSET
        else:
            invoice_prefix = self.invoice_prefix

        invoice_template: str | Unset = UNSET
        if not isinstance(self.invoice_template, Unset):
            invoice_template = self.invoice_template.value

        invoicing_enabled: bool | None | Unset
        if isinstance(self.invoicing_enabled, Unset):
            invoicing_enabled = UNSET
        else:
            invoicing_enabled = self.invoicing_enabled

        invoicing_history_enabled: bool | None | Unset
        if isinstance(self.invoicing_history_enabled, Unset):
            invoicing_history_enabled = UNSET
        else:
            invoicing_history_enabled = self.invoicing_history_enabled

        invoicing_is_up_to_date: bool | None | Unset
        if isinstance(self.invoicing_is_up_to_date, Unset):
            invoicing_is_up_to_date = UNSET
        else:
            invoicing_is_up_to_date = self.invoicing_is_up_to_date

        invoicing_notes: None | str | Unset
        if isinstance(self.invoicing_notes, Unset):
            invoicing_notes = UNSET
        else:
            invoicing_notes = self.invoicing_notes

        is_aging: bool | None | Unset
        if isinstance(self.is_aging, Unset):
            is_aging = UNSET
        else:
            is_aging = self.is_aging

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        is_floating_rate: bool | None | Unset
        if isinstance(self.is_floating_rate, Unset):
            is_floating_rate = UNSET
        else:
            is_floating_rate = self.is_floating_rate

        is_insourced: bool | None | Unset
        if isinstance(self.is_insourced, Unset):
            is_insourced = UNSET
        else:
            is_insourced = self.is_insourced

        is_manual_probability: bool | None | Unset
        if isinstance(self.is_manual_probability, Unset):
            is_manual_probability = UNSET
        else:
            is_manual_probability = self.is_manual_probability

        is_refused: bool | None | Unset
        if isinstance(self.is_refused, Unset):
            is_refused = UNSET
        else:
            is_refused = self.is_refused

        is_updating: bool | None | Unset
        if isinstance(self.is_updating, Unset):
            is_updating = UNSET
        else:
            is_updating = self.is_updating

        language: str | Unset = UNSET
        if not isinstance(self.language, Unset):
            language = self.language.value

        last_action_date: None | str | Unset
        if isinstance(self.last_action_date, Unset):
            last_action_date = UNSET
        elif isinstance(self.last_action_date, datetime.date):
            last_action_date = self.last_action_date.isoformat()
        else:
            last_action_date = self.last_action_date

        latitude: float | None | Unset
        if isinstance(self.latitude, Unset):
            latitude = UNSET
        else:
            latitude = self.latitude

        longitude: float | None | Unset
        if isinstance(self.longitude, Unset):
            longitude = UNSET
        else:
            longitude = self.longitude

        mandate_fees_enabled: bool | None | Unset
        if isinstance(self.mandate_fees_enabled, Unset):
            mandate_fees_enabled = UNSET
        else:
            mandate_fees_enabled = self.mandate_fees_enabled

        margin_budgeted: float | None | Unset
        if isinstance(self.margin_budgeted, Unset):
            margin_budgeted = UNSET
        else:
            margin_budgeted = self.margin_budgeted

        margin_budgeted_pct: None | str | Unset
        if isinstance(self.margin_budgeted_pct, Unset):
            margin_budgeted_pct = UNSET
        else:
            margin_budgeted_pct = self.margin_budgeted_pct

        master: int | None | Unset
        if isinstance(self.master, Unset):
            master = UNSET
        else:
            master = self.master

        multi_payers_enabled: bool | None | Unset
        if isinstance(self.multi_payers_enabled, Unset):
            multi_payers_enabled = UNSET
        else:
            multi_payers_enabled = self.multi_payers_enabled

        new_advance_coefficient: bool | None | Unset
        if isinstance(self.new_advance_coefficient, Unset):
            new_advance_coefficient = UNSET
        else:
            new_advance_coefficient = self.new_advance_coefficient

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        num_visits: int | None | Unset
        if isinstance(self.num_visits, Unset):
            num_visits = UNSET
        else:
            num_visits = self.num_visits

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        orgusers: None | str | Unset
        if isinstance(self.orgusers, Unset):
            orgusers = UNSET
        else:
            orgusers = self.orgusers

        outsourcing_enabled: bool | None | Unset
        if isinstance(self.outsourcing_enabled, Unset):
            outsourcing_enabled = UNSET
        else:
            outsourcing_enabled = self.outsourcing_enabled

        pct_doc_pricing_enabled: bool | None | Unset
        if isinstance(self.pct_doc_pricing_enabled, Unset):
            pct_doc_pricing_enabled = UNSET
        else:
            pct_doc_pricing_enabled = self.pct_doc_pricing_enabled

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

        phases_locked: bool | None | Unset
        if isinstance(self.phases_locked, Unset):
            phases_locked = UNSET
        else:
            phases_locked = self.phases_locked

        photo: None | str | Unset
        if isinstance(self.photo, Unset):
            photo = UNSET
        else:
            photo = self.photo

        plan_code_format: None | str | Unset
        if isinstance(self.plan_code_format, Unset):
            plan_code_format = UNSET
        else:
            plan_code_format = self.plan_code_format

        plan_mockup_independently: bool | None | Unset
        if isinstance(self.plan_mockup_independently, Unset):
            plan_mockup_independently = UNSET
        else:
            plan_mockup_independently = self.plan_mockup_independently

        planning_enabled: bool | None | Unset
        if isinstance(self.planning_enabled, Unset):
            planning_enabled = UNSET
        else:
            planning_enabled = self.planning_enabled

        postal_code: None | str | Unset
        if isinstance(self.postal_code, Unset):
            postal_code = UNSET
        else:
            postal_code = self.postal_code

        probability: float | None | Unset
        if isinstance(self.probability, Unset):
            probability = UNSET
        else:
            probability = self.probability

        production_discount: float | None | Unset
        if isinstance(self.production_discount, Unset):
            production_discount = UNSET
        else:
            production_discount = self.production_discount

        progress: float | None | Unset
        if isinstance(self.progress, Unset):
            progress = UNSET
        else:
            progress = self.progress

        progress_validation_enabled: bool | None | Unset
        if isinstance(self.progress_validation_enabled, Unset):
            progress_validation_enabled = UNSET
        else:
            progress_validation_enabled = self.progress_validation_enabled

        project_tags: list[int | None] | None | Unset
        if isinstance(self.project_tags, Unset):
            project_tags = UNSET
        elif isinstance(self.project_tags, list):
            project_tags = []
            for project_tags_type_0_item_data in self.project_tags:
                project_tags_type_0_item: int | None
                project_tags_type_0_item = project_tags_type_0_item_data
                project_tags.append(project_tags_type_0_item)

        else:
            project_tags = self.project_tags

        project_title: None | str | Unset
        if isinstance(self.project_title, Unset):
            project_title = UNSET
        else:
            project_title = self.project_title

        project_type: str | Unset = UNSET
        if not isinstance(self.project_type, Unset):
            project_type = self.project_type.value

        project_users: list[int | None] | None | Unset
        if isinstance(self.project_users, Unset):
            project_users = UNSET
        elif isinstance(self.project_users, list):
            project_users = []
            for project_users_type_0_item_data in self.project_users:
                project_users_type_0_item: int | None
                project_users_type_0_item = project_users_type_0_item_data
                project_users.append(project_users_type_0_item)

        else:
            project_users = self.project_users

        project_zone_fees_base: float | None | Unset
        if isinstance(self.project_zone_fees_base, Unset):
            project_zone_fees_base = UNSET
        else:
            project_zone_fees_base = self.project_zone_fees_base

        project_zone_fees_contract: float | None | Unset
        if isinstance(self.project_zone_fees_contract, Unset):
            project_zone_fees_contract = UNSET
        else:
            project_zone_fees_contract = self.project_zone_fees_contract

        proposal_currency_rate: float | None | Unset
        if isinstance(self.proposal_currency_rate, Unset):
            proposal_currency_rate = UNSET
        else:
            proposal_currency_rate = self.proposal_currency_rate

        proposal_date: None | str | Unset
        if isinstance(self.proposal_date, Unset):
            proposal_date = UNSET
        elif isinstance(self.proposal_date, datetime.date):
            proposal_date = self.proposal_date.isoformat()
        else:
            proposal_date = self.proposal_date

        public_index_date: None | str | Unset
        if isinstance(self.public_index_date, Unset):
            public_index_date = UNSET
        elif isinstance(self.public_index_date, datetime.date):
            public_index_date = self.public_index_date.isoformat()
        else:
            public_index_date = self.public_index_date

        public_index_source: str | Unset = UNSET
        if not isinstance(self.public_index_source, Unset):
            public_index_source = self.public_index_source.value

        public_index_value: float | None | Unset
        if isinstance(self.public_index_value, Unset):
            public_index_value = UNSET
        else:
            public_index_value = self.public_index_value

        public_indices_enabled: bool | None | Unset
        if isinstance(self.public_indices_enabled, Unset):
            public_indices_enabled = UNSET
        else:
            public_indices_enabled = self.public_indices_enabled

        refused_notes: None | str | Unset
        if isinstance(self.refused_notes, Unset):
            refused_notes = UNSET
        else:
            refused_notes = self.refused_notes

        remove_advance_from_phases: bool | None | Unset
        if isinstance(self.remove_advance_from_phases, Unset):
            remove_advance_from_phases = UNSET
        else:
            remove_advance_from_phases = self.remove_advance_from_phases

        rendering_price: None | str | Unset
        if isinstance(self.rendering_price, Unset):
            rendering_price = UNSET
        else:
            rendering_price = self.rendering_price

        resources_synced_with_budget: bool | None | Unset
        if isinstance(self.resources_synced_with_budget, Unset):
            resources_synced_with_budget = UNSET
        else:
            resources_synced_with_budget = self.resources_synced_with_budget

        revenue_planning_enabled: bool | None | Unset
        if isinstance(self.revenue_planning_enabled, Unset):
            revenue_planning_enabled = UNSET
        else:
            revenue_planning_enabled = self.revenue_planning_enabled

        revision_factor1: float | None | Unset
        if isinstance(self.revision_factor1, Unset):
            revision_factor1 = UNSET
        else:
            revision_factor1 = self.revision_factor1

        revision_factor2: float | None | Unset
        if isinstance(self.revision_factor2, Unset):
            revision_factor2 = UNSET
        else:
            revision_factor2 = self.revision_factor2

        revision_method: str | Unset = UNSET
        if not isinstance(self.revision_method, Unset):
            revision_method = self.revision_method.value

        revision_precision: float | None | Unset
        if isinstance(self.revision_precision, Unset):
            revision_precision = UNSET
        else:
            revision_precision = self.revision_precision

        revision_round_up: bool | None | Unset
        if isinstance(self.revision_round_up, Unset):
            revision_round_up = UNSET
        else:
            revision_round_up = self.revision_round_up

        round_phase_fees: bool | None | Unset
        if isinstance(self.round_phase_fees, Unset):
            round_phase_fees = UNSET
        else:
            round_phase_fees = self.round_phase_fees

        sage_id: None | str | Unset
        if isinstance(self.sage_id, Unset):
            sage_id = UNSET
        else:
            sage_id = self.sage_id

        sales_account: int | None | Unset
        if isinstance(self.sales_account, Unset):
            sales_account = UNSET
        else:
            sales_account = self.sales_account

        scheduling_enabled: bool | None | Unset
        if isinstance(self.scheduling_enabled, Unset):
            scheduling_enabled = UNSET
        else:
            scheduling_enabled = self.scheduling_enabled

        show_client_vat_id: bool | None | Unset
        if isinstance(self.show_client_vat_id, Unset):
            show_client_vat_id = UNSET
        else:
            show_client_vat_id = self.show_client_vat_id

        signed: bool | None | Unset
        if isinstance(self.signed, Unset):
            signed = UNSET
        else:
            signed = self.signed

        slug: None | str | Unset
        if isinstance(self.slug, Unset):
            slug = UNSET
        else:
            slug = self.slug

        smtp_setting: int | None | Unset
        if isinstance(self.smtp_setting, Unset):
            smtp_setting = UNSET
        else:
            smtp_setting = self.smtp_setting

        stage: int | None | Unset
        if isinstance(self.stage, Unset):
            stage = UNSET
        else:
            stage = self.stage

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        starts_in_future: None | str | Unset
        if isinstance(self.starts_in_future, Unset):
            starts_in_future = UNSET
        else:
            starts_in_future = self.starts_in_future

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        surface_area: float | None | Unset
        if isinstance(self.surface_area, Unset):
            surface_area = UNSET
        else:
            surface_area = self.surface_area

        surface_unit: str | Unset = UNSET
        if not isinstance(self.surface_unit, Unset):
            surface_unit = self.surface_unit.value

        sync_billing_pct_with_invoicing: bool | None | Unset
        if isinstance(self.sync_billing_pct_with_invoicing, Unset):
            sync_billing_pct_with_invoicing = UNSET
        else:
            sync_billing_pct_with_invoicing = self.sync_billing_pct_with_invoicing

        tasks_enabled: bool | None | Unset
        if isinstance(self.tasks_enabled, Unset):
            tasks_enabled = UNSET
        else:
            tasks_enabled = self.tasks_enabled

        tax_account: int | None | Unset
        if isinstance(self.tax_account, Unset):
            tax_account = UNSET
        else:
            tax_account = self.tax_account

        tax_code: list[int | None] | None | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        elif isinstance(self.tax_code, list):
            tax_code = []
            for tax_code_type_0_item_data in self.tax_code:
                tax_code_type_0_item: int | None
                tax_code_type_0_item = tax_code_type_0_item_data
                tax_code.append(tax_code_type_0_item)

        else:
            tax_code = self.tax_code

        tax_enabled: bool | None | Unset
        if isinstance(self.tax_enabled, Unset):
            tax_enabled = UNSET
        else:
            tax_enabled = self.tax_enabled

        tax_rate: float | None | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        time_in_days: bool | None | Unset
        if isinstance(self.time_in_days, Unset):
            time_in_days = UNSET
        else:
            time_in_days = self.time_in_days

        timeline_dates_validated: bool | None | Unset
        if isinstance(self.timeline_dates_validated, Unset):
            timeline_dates_validated = UNSET
        else:
            timeline_dates_validated = self.timeline_dates_validated

        total_fees: float | None | Unset
        if isinstance(self.total_fees, Unset):
            total_fees = UNSET
        else:
            total_fees = self.total_fees

        total_fees_ref: float | None | Unset
        if isinstance(self.total_fees_ref, Unset):
            total_fees_ref = UNSET
        else:
            total_fees_ref = self.total_fees_ref

        trn: None | str | Unset
        if isinstance(self.trn, Unset):
            trn = UNSET
        else:
            trn = self.trn

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif (
            isinstance(self.type_, ProjectInputTypeType1)
            or isinstance(self.type_, ProjectInputTypeType2Type1)
            or isinstance(self.type_, ProjectInputTypeType3Type1)
        ):
            type_ = self.type_.value
        else:
            type_ = self.type_

        use_client_codes: bool | None | Unset
        if isinstance(self.use_client_codes, Unset):
            use_client_codes = UNSET
        else:
            use_client_codes = self.use_client_codes

        use_phase_codes: bool | None | Unset
        if isinstance(self.use_phase_codes, Unset):
            use_phase_codes = UNSET
        else:
            use_phase_codes = self.use_phase_codes

        user_planning_enabled: bool | None | Unset
        if isinstance(self.user_planning_enabled, Unset):
            user_planning_enabled = UNSET
        else:
            user_planning_enabled = self.user_planning_enabled

        user_scheduling_enabled: bool | None | Unset
        if isinstance(self.user_scheduling_enabled, Unset):
            user_scheduling_enabled = UNSET
        else:
            user_scheduling_enabled = self.user_scheduling_enabled

        zones_enabled: bool | None | Unset
        if isinstance(self.zones_enabled, Unset):
            zones_enabled = UNSET
        else:
            zones_enabled = self.zones_enabled

        zones_fees_enabled: bool | None | Unset
        if isinstance(self.zones_fees_enabled, Unset):
            zones_fees_enabled = UNSET
        else:
            zones_fees_enabled = self.zones_fees_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_number is not UNSET:
            field_dict["account_number"] = account_number
        if advance_payment is not UNSET:
            field_dict["advance_payment"] = advance_payment
        if advance_payment_pct is not UNSET:
            field_dict["advance_payment_pct"] = advance_payment_pct
        if advanced_costs_enabled is not UNSET:
            field_dict["advanced_costs_enabled"] = advanced_costs_enabled
        if advanced_planning_enabled is not UNSET:
            field_dict["advanced_planning_enabled"] = advanced_planning_enabled
        if annex_fees is not UNSET:
            field_dict["annex_fees"] = annex_fees
        if areas is not UNSET:
            field_dict["areas"] = areas
        if bank is not UNSET:
            field_dict["bank"] = bank
        if billing_is_late is not UNSET:
            field_dict["billing_is_late"] = billing_is_late
        if billing_method is not UNSET:
            field_dict["billing_method"] = billing_method
        if billing_option is not UNSET:
            field_dict["billing_option"] = billing_option
        if billing_planned is not UNSET:
            field_dict["billing_planned"] = billing_planned
        if billing_team is not UNSET:
            field_dict["billing_team"] = billing_team
        if board_price is not UNSET:
            field_dict["board_price"] = board_price
        if budget_calculation_method is not UNSET:
            field_dict["budget_calculation_method"] = budget_calculation_method
        if budget_synced_with_resources is not UNSET:
            field_dict["budget_synced_with_resources"] = budget_synced_with_resources
        if business_title is not UNSET:
            field_dict["business_title"] = business_title
        if case_number is not UNSET:
            field_dict["case_number"] = case_number
        if city is not UNSET:
            field_dict["city"] = city
        if client is not UNSET:
            field_dict["client"] = client
        if client_address is not UNSET:
            field_dict["client_address"] = client_address
        if client_company_name is not UNSET:
            field_dict["client_company_name"] = client_company_name
        if client_currency is not UNSET:
            field_dict["client_currency"] = client_currency
        if client_email is not UNSET:
            field_dict["client_email"] = client_email
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if client_number is not UNSET:
            field_dict["client_number"] = client_number
        if client_phone is not UNSET:
            field_dict["client_phone"] = client_phone
        if construction_cost is not UNSET:
            field_dict["construction_cost"] = construction_cost
        if contractor_invoicing_enabled is not UNSET:
            field_dict["contractor_invoicing_enabled"] = contractor_invoicing_enabled
        if cost_budgeted is not UNSET:
            field_dict["cost_budgeted"] = cost_budgeted
        if cost_budgeted_external is not UNSET:
            field_dict["cost_budgeted_external"] = cost_budgeted_external
        if cost_budgeted_internal is not UNSET:
            field_dict["cost_budgeted_internal"] = cost_budgeted_internal
        if cost_budgeted_pct is not UNSET:
            field_dict["cost_budgeted_pct"] = cost_budgeted_pct
        if cost_external_pct_budgeted is not UNSET:
            field_dict["cost_external_pct_budgeted"] = cost_external_pct_budgeted
        if cost_internal_pct_budgeted is not UNSET:
            field_dict["cost_internal_pct_budgeted"] = cost_internal_pct_budgeted
        if cost_per_surface_unit is not UNSET:
            field_dict["cost_per_surface_unit"] = cost_per_surface_unit
        if costs_enabled is not UNSET:
            field_dict["costs_enabled"] = costs_enabled
        if costs_validated is not UNSET:
            field_dict["costs_validated"] = costs_validated
        if country is not UNSET:
            field_dict["country"] = country
        if currency is not UNSET:
            field_dict["currency"] = currency
        if date_signed is not UNSET:
            field_dict["date_signed"] = date_signed
        if default_discount_pct is not UNSET:
            field_dict["default_discount_pct"] = default_discount_pct
        if default_fee_pct is not UNSET:
            field_dict["default_fee_pct"] = default_fee_pct
        if default_ffne_fee_pct is not UNSET:
            field_dict["default_ffne_fee_pct"] = default_ffne_fee_pct
        if default_ffne_surface_price is not UNSET:
            field_dict["default_ffne_surface_price"] = default_ffne_surface_price
        if default_forecast_type is not UNSET:
            field_dict["default_forecast_type"] = default_forecast_type
        if default_invoice_additional_text is not UNSET:
            field_dict["default_invoice_additional_text"] = default_invoice_additional_text
        if default_invoice_additional_text_en is not UNSET:
            field_dict["default_invoice_additional_text_en"] = default_invoice_additional_text_en
        if default_invoice_additional_text_fr is not UNSET:
            field_dict["default_invoice_additional_text_fr"] = default_invoice_additional_text_fr
        if default_invoice_mission is not UNSET:
            field_dict["default_invoice_mission"] = default_invoice_mission
        if default_invoice_mission_en is not UNSET:
            field_dict["default_invoice_mission_en"] = default_invoice_mission_en
        if default_invoice_mission_fr is not UNSET:
            field_dict["default_invoice_mission_fr"] = default_invoice_mission_fr
        if default_invoice_purchase_order is not UNSET:
            field_dict["default_invoice_purchase_order"] = default_invoice_purchase_order
        if default_invoice_purchase_order_en is not UNSET:
            field_dict["default_invoice_purchase_order_en"] = default_invoice_purchase_order_en
        if default_invoice_purchase_order_fr is not UNSET:
            field_dict["default_invoice_purchase_order_fr"] = default_invoice_purchase_order_fr
        if default_styleguide is not UNSET:
            field_dict["default_styleguide"] = default_styleguide
        if default_surface_price is not UNSET:
            field_dict["default_surface_price"] = default_surface_price
        if deliverable_tax_rates_enabled is not UNSET:
            field_dict["deliverable_tax_rates_enabled"] = deliverable_tax_rates_enabled
        if deliverables_enabled is not UNSET:
            field_dict["deliverables_enabled"] = deliverables_enabled
        if departments_enabled is not UNSET:
            field_dict["departments_enabled"] = departments_enabled
        if description is not UNSET:
            field_dict["description"] = description
        if dynamic_projections_enabled is not UNSET:
            field_dict["dynamic_projections_enabled"] = dynamic_projections_enabled
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if ends_in_future is not UNSET:
            field_dict["ends_in_future"] = ends_in_future
        if fee_project_fees_base is not UNSET:
            field_dict["fee_project_fees_base"] = fee_project_fees_base
        if fees_enabled is not UNSET:
            field_dict["fees_enabled"] = fees_enabled
        if fees_per_surface_unit is not UNSET:
            field_dict["fees_per_surface_unit"] = fees_per_surface_unit
        if ffne_budget_margin is not UNSET:
            field_dict["ffne_budget_margin"] = ffne_budget_margin
        if ffne_cost_is_invoiced is not UNSET:
            field_dict["ffne_cost_is_invoiced"] = ffne_cost_is_invoiced
        if ffne_fees_margin is not UNSET:
            field_dict["ffne_fees_margin"] = ffne_fees_margin
        if ffne_is_validated is not UNSET:
            field_dict["ffne_is_validated"] = ffne_is_validated
        if ffne_other_margin is not UNSET:
            field_dict["ffne_other_margin"] = ffne_other_margin
        if files_enabled is not UNSET:
            field_dict["files_enabled"] = files_enabled
        if followup_date is not UNSET:
            field_dict["followup_date"] = followup_date
        if forecast_ruleset is not UNSET:
            field_dict["forecast_ruleset"] = forecast_ruleset
        if has_alert is not UNSET:
            field_dict["has_alert"] = has_alert
        if has_ffne is not UNSET:
            field_dict["has_ffne"] = has_ffne
        if has_mockup is not UNSET:
            field_dict["has_mockup"] = has_mockup
        if has_prescriptions is not UNSET:
            field_dict["has_prescriptions"] = has_prescriptions
        if insource_margin is not UNSET:
            field_dict["insource_margin"] = insource_margin
        if insource_team is not UNSET:
            field_dict["insource_team"] = insource_team
        if insourcing_month_delay is not UNSET:
            field_dict["insourcing_month_delay"] = insourcing_month_delay
        if insurance is not UNSET:
            field_dict["insurance"] = insurance
        if insurance_enabled is not UNSET:
            field_dict["insurance_enabled"] = insurance_enabled
        if insurance_pct is not UNSET:
            field_dict["insurance_pct"] = insurance_pct
        if intragroup_projects_enabled is not UNSET:
            field_dict["intragroup_projects_enabled"] = intragroup_projects_enabled
        if invoice_email_bcc is not UNSET:
            field_dict["invoice_email_bcc"] = invoice_email_bcc
        if invoice_email_body is not UNSET:
            field_dict["invoice_email_body"] = invoice_email_body
        if invoice_email_cc is not UNSET:
            field_dict["invoice_email_cc"] = invoice_email_cc
        if invoice_email_from is not UNSET:
            field_dict["invoice_email_from"] = invoice_email_from
        if invoice_email_subject is not UNSET:
            field_dict["invoice_email_subject"] = invoice_email_subject
        if invoice_email_template is not UNSET:
            field_dict["invoice_email_template"] = invoice_email_template
        if invoice_email_to is not UNSET:
            field_dict["invoice_email_to"] = invoice_email_to
        if invoice_followup_template is not UNSET:
            field_dict["invoice_followup_template"] = invoice_followup_template
        if invoice_font_size is not UNSET:
            field_dict["invoice_font_size"] = invoice_font_size
        if invoice_name_from is not UNSET:
            field_dict["invoice_name_from"] = invoice_name_from
        if invoice_planning_is_up_to_date is not UNSET:
            field_dict["invoice_planning_is_up_to_date"] = invoice_planning_is_up_to_date
        if invoice_prefix is not UNSET:
            field_dict["invoice_prefix"] = invoice_prefix
        if invoice_template is not UNSET:
            field_dict["invoice_template"] = invoice_template
        if invoicing_enabled is not UNSET:
            field_dict["invoicing_enabled"] = invoicing_enabled
        if invoicing_history_enabled is not UNSET:
            field_dict["invoicing_history_enabled"] = invoicing_history_enabled
        if invoicing_is_up_to_date is not UNSET:
            field_dict["invoicing_is_up_to_date"] = invoicing_is_up_to_date
        if invoicing_notes is not UNSET:
            field_dict["invoicing_notes"] = invoicing_notes
        if is_aging is not UNSET:
            field_dict["is_aging"] = is_aging
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if is_floating_rate is not UNSET:
            field_dict["is_floating_rate"] = is_floating_rate
        if is_insourced is not UNSET:
            field_dict["is_insourced"] = is_insourced
        if is_manual_probability is not UNSET:
            field_dict["is_manual_probability"] = is_manual_probability
        if is_refused is not UNSET:
            field_dict["is_refused"] = is_refused
        if is_updating is not UNSET:
            field_dict["is_updating"] = is_updating
        if language is not UNSET:
            field_dict["language"] = language
        if last_action_date is not UNSET:
            field_dict["last_action_date"] = last_action_date
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if mandate_fees_enabled is not UNSET:
            field_dict["mandate_fees_enabled"] = mandate_fees_enabled
        if margin_budgeted is not UNSET:
            field_dict["margin_budgeted"] = margin_budgeted
        if margin_budgeted_pct is not UNSET:
            field_dict["margin_budgeted_pct"] = margin_budgeted_pct
        if master is not UNSET:
            field_dict["master"] = master
        if multi_payers_enabled is not UNSET:
            field_dict["multi_payers_enabled"] = multi_payers_enabled
        if new_advance_coefficient is not UNSET:
            field_dict["new_advance_coefficient"] = new_advance_coefficient
        if notes is not UNSET:
            field_dict["notes"] = notes
        if num_visits is not UNSET:
            field_dict["num_visits"] = num_visits
        if order is not UNSET:
            field_dict["order"] = order
        if orgusers is not UNSET:
            field_dict["orgusers"] = orgusers
        if outsourcing_enabled is not UNSET:
            field_dict["outsourcing_enabled"] = outsourcing_enabled
        if pct_doc_pricing_enabled is not UNSET:
            field_dict["pct_doc_pricing_enabled"] = pct_doc_pricing_enabled
        if phases is not UNSET:
            field_dict["phases"] = phases
        if phases_locked is not UNSET:
            field_dict["phases_locked"] = phases_locked
        if photo is not UNSET:
            field_dict["photo"] = photo
        if plan_code_format is not UNSET:
            field_dict["plan_code_format"] = plan_code_format
        if plan_mockup_independently is not UNSET:
            field_dict["plan_mockup_independently"] = plan_mockup_independently
        if planning_enabled is not UNSET:
            field_dict["planning_enabled"] = planning_enabled
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if probability is not UNSET:
            field_dict["probability"] = probability
        if production_discount is not UNSET:
            field_dict["production_discount"] = production_discount
        if progress is not UNSET:
            field_dict["progress"] = progress
        if progress_validation_enabled is not UNSET:
            field_dict["progress_validation_enabled"] = progress_validation_enabled
        if project_tags is not UNSET:
            field_dict["project_tags"] = project_tags
        if project_title is not UNSET:
            field_dict["project_title"] = project_title
        if project_type is not UNSET:
            field_dict["project_type"] = project_type
        if project_users is not UNSET:
            field_dict["project_users"] = project_users
        if project_zone_fees_base is not UNSET:
            field_dict["project_zone_fees_base"] = project_zone_fees_base
        if project_zone_fees_contract is not UNSET:
            field_dict["project_zone_fees_contract"] = project_zone_fees_contract
        if proposal_currency_rate is not UNSET:
            field_dict["proposal_currency_rate"] = proposal_currency_rate
        if proposal_date is not UNSET:
            field_dict["proposal_date"] = proposal_date
        if public_index_date is not UNSET:
            field_dict["public_index_date"] = public_index_date
        if public_index_source is not UNSET:
            field_dict["public_index_source"] = public_index_source
        if public_index_value is not UNSET:
            field_dict["public_index_value"] = public_index_value
        if public_indices_enabled is not UNSET:
            field_dict["public_indices_enabled"] = public_indices_enabled
        if refused_notes is not UNSET:
            field_dict["refused_notes"] = refused_notes
        if remove_advance_from_phases is not UNSET:
            field_dict["remove_advance_from_phases"] = remove_advance_from_phases
        if rendering_price is not UNSET:
            field_dict["rendering_price"] = rendering_price
        if resources_synced_with_budget is not UNSET:
            field_dict["resources_synced_with_budget"] = resources_synced_with_budget
        if revenue_planning_enabled is not UNSET:
            field_dict["revenue_planning_enabled"] = revenue_planning_enabled
        if revision_factor1 is not UNSET:
            field_dict["revision_factor1"] = revision_factor1
        if revision_factor2 is not UNSET:
            field_dict["revision_factor2"] = revision_factor2
        if revision_method is not UNSET:
            field_dict["revision_method"] = revision_method
        if revision_precision is not UNSET:
            field_dict["revision_precision"] = revision_precision
        if revision_round_up is not UNSET:
            field_dict["revision_round_up"] = revision_round_up
        if round_phase_fees is not UNSET:
            field_dict["round_phase_fees"] = round_phase_fees
        if sage_id is not UNSET:
            field_dict["sage_id"] = sage_id
        if sales_account is not UNSET:
            field_dict["sales_account"] = sales_account
        if scheduling_enabled is not UNSET:
            field_dict["scheduling_enabled"] = scheduling_enabled
        if show_client_vat_id is not UNSET:
            field_dict["show_client_vat_id"] = show_client_vat_id
        if signed is not UNSET:
            field_dict["signed"] = signed
        if slug is not UNSET:
            field_dict["slug"] = slug
        if smtp_setting is not UNSET:
            field_dict["smtp_setting"] = smtp_setting
        if stage is not UNSET:
            field_dict["stage"] = stage
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if starts_in_future is not UNSET:
            field_dict["starts_in_future"] = starts_in_future
        if status is not UNSET:
            field_dict["status"] = status
        if surface_area is not UNSET:
            field_dict["surface_area"] = surface_area
        if surface_unit is not UNSET:
            field_dict["surface_unit"] = surface_unit
        if sync_billing_pct_with_invoicing is not UNSET:
            field_dict["sync_billing_pct_with_invoicing"] = sync_billing_pct_with_invoicing
        if tasks_enabled is not UNSET:
            field_dict["tasks_enabled"] = tasks_enabled
        if tax_account is not UNSET:
            field_dict["tax_account"] = tax_account
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if tax_enabled is not UNSET:
            field_dict["tax_enabled"] = tax_enabled
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if team is not UNSET:
            field_dict["team"] = team
        if time_in_days is not UNSET:
            field_dict["time_in_days"] = time_in_days
        if timeline_dates_validated is not UNSET:
            field_dict["timeline_dates_validated"] = timeline_dates_validated
        if total_fees is not UNSET:
            field_dict["total_fees"] = total_fees
        if total_fees_ref is not UNSET:
            field_dict["total_fees_ref"] = total_fees_ref
        if trn is not UNSET:
            field_dict["trn"] = trn
        if type_ is not UNSET:
            field_dict["type"] = type_
        if use_client_codes is not UNSET:
            field_dict["use_client_codes"] = use_client_codes
        if use_phase_codes is not UNSET:
            field_dict["use_phase_codes"] = use_phase_codes
        if user_planning_enabled is not UNSET:
            field_dict["user_planning_enabled"] = user_planning_enabled
        if user_scheduling_enabled is not UNSET:
            field_dict["user_scheduling_enabled"] = user_scheduling_enabled
        if zones_enabled is not UNSET:
            field_dict["zones_enabled"] = zones_enabled
        if zones_fees_enabled is not UNSET:
            field_dict["zones_fees_enabled"] = zones_fees_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_account_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_number = _parse_account_number(d.pop("account_number", UNSET))

        def _parse_advance_payment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        advance_payment = _parse_advance_payment(d.pop("advance_payment", UNSET))

        def _parse_advance_payment_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        advance_payment_pct = _parse_advance_payment_pct(d.pop("advance_payment_pct", UNSET))

        def _parse_advanced_costs_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        advanced_costs_enabled = _parse_advanced_costs_enabled(
            d.pop("advanced_costs_enabled", UNSET)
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

        def _parse_annex_fees(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        annex_fees = _parse_annex_fees(d.pop("annex_fees", UNSET))

        def _parse_areas(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                areas_type_0 = []
                _areas_type_0 = data
                for areas_type_0_item_data in _areas_type_0:

                    def _parse_areas_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    areas_type_0_item = _parse_areas_type_0_item(areas_type_0_item_data)

                    areas_type_0.append(areas_type_0_item)

                return areas_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        areas = _parse_areas(d.pop("areas", UNSET))

        def _parse_bank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bank = _parse_bank(d.pop("bank", UNSET))

        def _parse_billing_is_late(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        billing_is_late = _parse_billing_is_late(d.pop("billing_is_late", UNSET))

        _billing_method = d.pop("billing_method", UNSET)
        billing_method: ProjectInputBillingMethod | Unset
        if isinstance(_billing_method, Unset):
            billing_method = UNSET
        else:
            billing_method = ProjectInputBillingMethod(_billing_method)

        _billing_option = d.pop("billing_option", UNSET)
        billing_option: ProjectInputBillingOption | Unset
        if isinstance(_billing_option, Unset):
            billing_option = UNSET
        else:
            billing_option = ProjectInputBillingOption(_billing_option)

        def _parse_billing_planned(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        billing_planned = _parse_billing_planned(d.pop("billing_planned", UNSET))

        def _parse_billing_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        billing_team = _parse_billing_team(d.pop("billing_team", UNSET))

        def _parse_board_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        board_price = _parse_board_price(d.pop("board_price", UNSET))

        _budget_calculation_method = d.pop("budget_calculation_method", UNSET)
        budget_calculation_method: ProjectInputBudgetCalculationMethod | Unset
        if isinstance(_budget_calculation_method, Unset):
            budget_calculation_method = UNSET
        else:
            budget_calculation_method = ProjectInputBudgetCalculationMethod(
                _budget_calculation_method
            )

        def _parse_budget_synced_with_resources(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        budget_synced_with_resources = _parse_budget_synced_with_resources(
            d.pop("budget_synced_with_resources", UNSET)
        )

        def _parse_business_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        business_title = _parse_business_title(d.pop("business_title", UNSET))

        def _parse_case_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        case_number = _parse_case_number(d.pop("case_number", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))

        def _parse_client(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client = _parse_client(d.pop("client", UNSET))

        def _parse_client_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_address = _parse_client_address(d.pop("client_address", UNSET))

        def _parse_client_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_company_name = _parse_client_company_name(d.pop("client_company_name", UNSET))

        def _parse_client_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client_currency = _parse_client_currency(d.pop("client_currency", UNSET))

        def _parse_client_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_email = _parse_client_email(d.pop("client_email", UNSET))

        def _parse_client_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_name = _parse_client_name(d.pop("client_name", UNSET))

        def _parse_client_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_number = _parse_client_number(d.pop("client_number", UNSET))

        def _parse_client_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_phone = _parse_client_phone(d.pop("client_phone", UNSET))

        def _parse_construction_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        construction_cost = _parse_construction_cost(d.pop("construction_cost", UNSET))

        def _parse_contractor_invoicing_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        contractor_invoicing_enabled = _parse_contractor_invoicing_enabled(
            d.pop("contractor_invoicing_enabled", UNSET)
        )

        def _parse_cost_budgeted(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_budgeted = _parse_cost_budgeted(d.pop("cost_budgeted", UNSET))

        def _parse_cost_budgeted_external(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_budgeted_external = _parse_cost_budgeted_external(
            d.pop("cost_budgeted_external", UNSET)
        )

        def _parse_cost_budgeted_internal(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_budgeted_internal = _parse_cost_budgeted_internal(
            d.pop("cost_budgeted_internal", UNSET)
        )

        def _parse_cost_budgeted_pct(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_budgeted_pct = _parse_cost_budgeted_pct(d.pop("cost_budgeted_pct", UNSET))

        def _parse_cost_external_pct_budgeted(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_external_pct_budgeted = _parse_cost_external_pct_budgeted(
            d.pop("cost_external_pct_budgeted", UNSET)
        )

        def _parse_cost_internal_pct_budgeted(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_internal_pct_budgeted = _parse_cost_internal_pct_budgeted(
            d.pop("cost_internal_pct_budgeted", UNSET)
        )

        def _parse_cost_per_surface_unit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_per_surface_unit = _parse_cost_per_surface_unit(d.pop("cost_per_surface_unit", UNSET))

        def _parse_costs_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        costs_enabled = _parse_costs_enabled(d.pop("costs_enabled", UNSET))

        def _parse_costs_validated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        costs_validated = _parse_costs_validated(d.pop("costs_validated", UNSET))

        _country = d.pop("country", UNSET)
        country: ProjectInputCountry | Unset
        if isinstance(_country, Unset):
            country = UNSET
        else:
            country = ProjectInputCountry(_country)

        def _parse_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_date_signed(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_signed_type_0 = datetime.date.fromisoformat(data)

                return date_signed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date_signed = _parse_date_signed(d.pop("date_signed", UNSET))

        def _parse_default_discount_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        default_discount_pct = _parse_default_discount_pct(d.pop("default_discount_pct", UNSET))

        def _parse_default_fee_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        default_fee_pct = _parse_default_fee_pct(d.pop("default_fee_pct", UNSET))

        def _parse_default_ffne_fee_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        default_ffne_fee_pct = _parse_default_ffne_fee_pct(d.pop("default_ffne_fee_pct", UNSET))

        def _parse_default_ffne_surface_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_ffne_surface_price = _parse_default_ffne_surface_price(
            d.pop("default_ffne_surface_price", UNSET)
        )

        _default_forecast_type = d.pop("default_forecast_type", UNSET)
        default_forecast_type: ProjectInputDefaultForecastType | Unset
        if isinstance(_default_forecast_type, Unset):
            default_forecast_type = UNSET
        else:
            default_forecast_type = ProjectInputDefaultForecastType(_default_forecast_type)

        def _parse_default_invoice_additional_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_additional_text = _parse_default_invoice_additional_text(
            d.pop("default_invoice_additional_text", UNSET)
        )

        def _parse_default_invoice_additional_text_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_additional_text_en = _parse_default_invoice_additional_text_en(
            d.pop("default_invoice_additional_text_en", UNSET)
        )

        def _parse_default_invoice_additional_text_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_additional_text_fr = _parse_default_invoice_additional_text_fr(
            d.pop("default_invoice_additional_text_fr", UNSET)
        )

        def _parse_default_invoice_mission(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_mission = _parse_default_invoice_mission(
            d.pop("default_invoice_mission", UNSET)
        )

        def _parse_default_invoice_mission_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_mission_en = _parse_default_invoice_mission_en(
            d.pop("default_invoice_mission_en", UNSET)
        )

        def _parse_default_invoice_mission_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_mission_fr = _parse_default_invoice_mission_fr(
            d.pop("default_invoice_mission_fr", UNSET)
        )

        def _parse_default_invoice_purchase_order(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_purchase_order = _parse_default_invoice_purchase_order(
            d.pop("default_invoice_purchase_order", UNSET)
        )

        def _parse_default_invoice_purchase_order_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_purchase_order_en = _parse_default_invoice_purchase_order_en(
            d.pop("default_invoice_purchase_order_en", UNSET)
        )

        def _parse_default_invoice_purchase_order_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invoice_purchase_order_fr = _parse_default_invoice_purchase_order_fr(
            d.pop("default_invoice_purchase_order_fr", UNSET)
        )

        def _parse_default_styleguide(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_styleguide = _parse_default_styleguide(d.pop("default_styleguide", UNSET))

        def _parse_default_surface_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_surface_price = _parse_default_surface_price(d.pop("default_surface_price", UNSET))

        def _parse_deliverable_tax_rates_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deliverable_tax_rates_enabled = _parse_deliverable_tax_rates_enabled(
            d.pop("deliverable_tax_rates_enabled", UNSET)
        )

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

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_dynamic_projections_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        dynamic_projections_enabled = _parse_dynamic_projections_enabled(
            d.pop("dynamic_projections_enabled", UNSET)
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

        def _parse_ends_in_future(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ends_in_future = _parse_ends_in_future(d.pop("ends_in_future", UNSET))

        def _parse_fee_project_fees_base(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fee_project_fees_base = _parse_fee_project_fees_base(d.pop("fee_project_fees_base", UNSET))

        def _parse_fees_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        fees_enabled = _parse_fees_enabled(d.pop("fees_enabled", UNSET))

        def _parse_fees_per_surface_unit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fees_per_surface_unit = _parse_fees_per_surface_unit(d.pop("fees_per_surface_unit", UNSET))

        def _parse_ffne_budget_margin(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ffne_budget_margin = _parse_ffne_budget_margin(d.pop("ffne_budget_margin", UNSET))

        def _parse_ffne_cost_is_invoiced(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ffne_cost_is_invoiced = _parse_ffne_cost_is_invoiced(d.pop("ffne_cost_is_invoiced", UNSET))

        def _parse_ffne_fees_margin(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ffne_fees_margin = _parse_ffne_fees_margin(d.pop("ffne_fees_margin", UNSET))

        def _parse_ffne_is_validated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ffne_is_validated = _parse_ffne_is_validated(d.pop("ffne_is_validated", UNSET))

        def _parse_ffne_other_margin(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ffne_other_margin = _parse_ffne_other_margin(d.pop("ffne_other_margin", UNSET))

        def _parse_files_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        files_enabled = _parse_files_enabled(d.pop("files_enabled", UNSET))

        def _parse_followup_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                followup_date_type_0 = datetime.date.fromisoformat(data)

                return followup_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        followup_date = _parse_followup_date(d.pop("followup_date", UNSET))

        def _parse_forecast_ruleset(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        forecast_ruleset = _parse_forecast_ruleset(d.pop("forecast_ruleset", UNSET))

        def _parse_has_alert(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_alert = _parse_has_alert(d.pop("has_alert", UNSET))

        def _parse_has_ffne(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_ffne = _parse_has_ffne(d.pop("has_ffne", UNSET))

        def _parse_has_mockup(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_mockup = _parse_has_mockup(d.pop("has_mockup", UNSET))

        def _parse_has_prescriptions(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_prescriptions = _parse_has_prescriptions(d.pop("has_prescriptions", UNSET))

        def _parse_insource_margin(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        insource_margin = _parse_insource_margin(d.pop("insource_margin", UNSET))

        def _parse_insource_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        insource_team = _parse_insource_team(d.pop("insource_team", UNSET))

        def _parse_insourcing_month_delay(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        insourcing_month_delay = _parse_insourcing_month_delay(
            d.pop("insourcing_month_delay", UNSET)
        )

        def _parse_insurance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        insurance = _parse_insurance(d.pop("insurance", UNSET))

        def _parse_insurance_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        insurance_enabled = _parse_insurance_enabled(d.pop("insurance_enabled", UNSET))

        def _parse_insurance_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        insurance_pct = _parse_insurance_pct(d.pop("insurance_pct", UNSET))

        def _parse_intragroup_projects_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        intragroup_projects_enabled = _parse_intragroup_projects_enabled(
            d.pop("intragroup_projects_enabled", UNSET)
        )

        def _parse_invoice_email_bcc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_bcc = _parse_invoice_email_bcc(d.pop("invoice_email_bcc", UNSET))

        def _parse_invoice_email_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_body = _parse_invoice_email_body(d.pop("invoice_email_body", UNSET))

        def _parse_invoice_email_cc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_cc = _parse_invoice_email_cc(d.pop("invoice_email_cc", UNSET))

        def _parse_invoice_email_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_from = _parse_invoice_email_from(d.pop("invoice_email_from", UNSET))

        def _parse_invoice_email_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_subject = _parse_invoice_email_subject(d.pop("invoice_email_subject", UNSET))

        def _parse_invoice_email_template(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice_email_template = _parse_invoice_email_template(
            d.pop("invoice_email_template", UNSET)
        )

        def _parse_invoice_email_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_email_to = _parse_invoice_email_to(d.pop("invoice_email_to", UNSET))

        def _parse_invoice_followup_template(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice_followup_template = _parse_invoice_followup_template(
            d.pop("invoice_followup_template", UNSET)
        )

        def _parse_invoice_font_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        invoice_font_size = _parse_invoice_font_size(d.pop("invoice_font_size", UNSET))

        def _parse_invoice_name_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_name_from = _parse_invoice_name_from(d.pop("invoice_name_from", UNSET))

        def _parse_invoice_planning_is_up_to_date(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        invoice_planning_is_up_to_date = _parse_invoice_planning_is_up_to_date(
            d.pop("invoice_planning_is_up_to_date", UNSET)
        )

        def _parse_invoice_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_prefix = _parse_invoice_prefix(d.pop("invoice_prefix", UNSET))

        _invoice_template = d.pop("invoice_template", UNSET)
        invoice_template: ProjectInputInvoiceTemplate | Unset
        if isinstance(_invoice_template, Unset):
            invoice_template = UNSET
        else:
            invoice_template = ProjectInputInvoiceTemplate(_invoice_template)

        def _parse_invoicing_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        invoicing_enabled = _parse_invoicing_enabled(d.pop("invoicing_enabled", UNSET))

        def _parse_invoicing_history_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        invoicing_history_enabled = _parse_invoicing_history_enabled(
            d.pop("invoicing_history_enabled", UNSET)
        )

        def _parse_invoicing_is_up_to_date(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        invoicing_is_up_to_date = _parse_invoicing_is_up_to_date(
            d.pop("invoicing_is_up_to_date", UNSET)
        )

        def _parse_invoicing_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoicing_notes = _parse_invoicing_notes(d.pop("invoicing_notes", UNSET))

        def _parse_is_aging(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_aging = _parse_is_aging(d.pop("is_aging", UNSET))

        def _parse_is_archived(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_archived = _parse_is_archived(d.pop("is_archived", UNSET))

        def _parse_is_floating_rate(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_floating_rate = _parse_is_floating_rate(d.pop("is_floating_rate", UNSET))

        def _parse_is_insourced(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_insourced = _parse_is_insourced(d.pop("is_insourced", UNSET))

        def _parse_is_manual_probability(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_manual_probability = _parse_is_manual_probability(d.pop("is_manual_probability", UNSET))

        def _parse_is_refused(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_refused = _parse_is_refused(d.pop("is_refused", UNSET))

        def _parse_is_updating(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_updating = _parse_is_updating(d.pop("is_updating", UNSET))

        _language = d.pop("language", UNSET)
        language: ProjectInputLanguage | Unset
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = ProjectInputLanguage(_language)

        def _parse_last_action_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_action_date_type_0 = datetime.date.fromisoformat(data)

                return last_action_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        last_action_date = _parse_last_action_date(d.pop("last_action_date", UNSET))

        def _parse_latitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        latitude = _parse_latitude(d.pop("latitude", UNSET))

        def _parse_longitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        longitude = _parse_longitude(d.pop("longitude", UNSET))

        def _parse_mandate_fees_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mandate_fees_enabled = _parse_mandate_fees_enabled(d.pop("mandate_fees_enabled", UNSET))

        def _parse_margin_budgeted(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin_budgeted = _parse_margin_budgeted(d.pop("margin_budgeted", UNSET))

        def _parse_margin_budgeted_pct(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        margin_budgeted_pct = _parse_margin_budgeted_pct(d.pop("margin_budgeted_pct", UNSET))

        def _parse_master(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        master = _parse_master(d.pop("master", UNSET))

        def _parse_multi_payers_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multi_payers_enabled = _parse_multi_payers_enabled(d.pop("multi_payers_enabled", UNSET))

        def _parse_new_advance_coefficient(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        new_advance_coefficient = _parse_new_advance_coefficient(
            d.pop("new_advance_coefficient", UNSET)
        )

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        def _parse_num_visits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        num_visits = _parse_num_visits(d.pop("num_visits", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_orgusers(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        orgusers = _parse_orgusers(d.pop("orgusers", UNSET))

        def _parse_outsourcing_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        outsourcing_enabled = _parse_outsourcing_enabled(d.pop("outsourcing_enabled", UNSET))

        def _parse_pct_doc_pricing_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        pct_doc_pricing_enabled = _parse_pct_doc_pricing_enabled(
            d.pop("pct_doc_pricing_enabled", UNSET)
        )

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

        def _parse_phases_locked(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        phases_locked = _parse_phases_locked(d.pop("phases_locked", UNSET))

        def _parse_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo = _parse_photo(d.pop("photo", UNSET))

        def _parse_plan_code_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_code_format = _parse_plan_code_format(d.pop("plan_code_format", UNSET))

        def _parse_plan_mockup_independently(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        plan_mockup_independently = _parse_plan_mockup_independently(
            d.pop("plan_mockup_independently", UNSET)
        )

        def _parse_planning_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        planning_enabled = _parse_planning_enabled(d.pop("planning_enabled", UNSET))

        def _parse_postal_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        postal_code = _parse_postal_code(d.pop("postal_code", UNSET))

        def _parse_probability(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        probability = _parse_probability(d.pop("probability", UNSET))

        def _parse_production_discount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        production_discount = _parse_production_discount(d.pop("production_discount", UNSET))

        def _parse_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress = _parse_progress(d.pop("progress", UNSET))

        def _parse_progress_validation_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        progress_validation_enabled = _parse_progress_validation_enabled(
            d.pop("progress_validation_enabled", UNSET)
        )

        def _parse_project_tags(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                project_tags_type_0 = []
                _project_tags_type_0 = data
                for project_tags_type_0_item_data in _project_tags_type_0:

                    def _parse_project_tags_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    project_tags_type_0_item = _parse_project_tags_type_0_item(
                        project_tags_type_0_item_data
                    )

                    project_tags_type_0.append(project_tags_type_0_item)

                return project_tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        project_tags = _parse_project_tags(d.pop("project_tags", UNSET))

        def _parse_project_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_title = _parse_project_title(d.pop("project_title", UNSET))

        _project_type = d.pop("project_type", UNSET)
        project_type: ProjectInputProjectType | Unset
        if isinstance(_project_type, Unset):
            project_type = UNSET
        else:
            project_type = ProjectInputProjectType(_project_type)

        def _parse_project_users(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                project_users_type_0 = []
                _project_users_type_0 = data
                for project_users_type_0_item_data in _project_users_type_0:

                    def _parse_project_users_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    project_users_type_0_item = _parse_project_users_type_0_item(
                        project_users_type_0_item_data
                    )

                    project_users_type_0.append(project_users_type_0_item)

                return project_users_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        project_users = _parse_project_users(d.pop("project_users", UNSET))

        def _parse_project_zone_fees_base(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        project_zone_fees_base = _parse_project_zone_fees_base(
            d.pop("project_zone_fees_base", UNSET)
        )

        def _parse_project_zone_fees_contract(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        project_zone_fees_contract = _parse_project_zone_fees_contract(
            d.pop("project_zone_fees_contract", UNSET)
        )

        def _parse_proposal_currency_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        proposal_currency_rate = _parse_proposal_currency_rate(
            d.pop("proposal_currency_rate", UNSET)
        )

        def _parse_proposal_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposal_date_type_0 = datetime.date.fromisoformat(data)

                return proposal_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        proposal_date = _parse_proposal_date(d.pop("proposal_date", UNSET))

        def _parse_public_index_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                public_index_date_type_0 = datetime.date.fromisoformat(data)

                return public_index_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        public_index_date = _parse_public_index_date(d.pop("public_index_date", UNSET))

        _public_index_source = d.pop("public_index_source", UNSET)
        public_index_source: ProjectInputPublicIndexSource | Unset
        if isinstance(_public_index_source, Unset):
            public_index_source = UNSET
        else:
            public_index_source = ProjectInputPublicIndexSource(_public_index_source)

        def _parse_public_index_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        public_index_value = _parse_public_index_value(d.pop("public_index_value", UNSET))

        def _parse_public_indices_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        public_indices_enabled = _parse_public_indices_enabled(
            d.pop("public_indices_enabled", UNSET)
        )

        def _parse_refused_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        refused_notes = _parse_refused_notes(d.pop("refused_notes", UNSET))

        def _parse_remove_advance_from_phases(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        remove_advance_from_phases = _parse_remove_advance_from_phases(
            d.pop("remove_advance_from_phases", UNSET)
        )

        def _parse_rendering_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rendering_price = _parse_rendering_price(d.pop("rendering_price", UNSET))

        def _parse_resources_synced_with_budget(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        resources_synced_with_budget = _parse_resources_synced_with_budget(
            d.pop("resources_synced_with_budget", UNSET)
        )

        def _parse_revenue_planning_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        revenue_planning_enabled = _parse_revenue_planning_enabled(
            d.pop("revenue_planning_enabled", UNSET)
        )

        def _parse_revision_factor1(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        revision_factor1 = _parse_revision_factor1(d.pop("revision_factor1", UNSET))

        def _parse_revision_factor2(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        revision_factor2 = _parse_revision_factor2(d.pop("revision_factor2", UNSET))

        _revision_method = d.pop("revision_method", UNSET)
        revision_method: ProjectInputRevisionMethod | Unset
        if isinstance(_revision_method, Unset):
            revision_method = UNSET
        else:
            revision_method = ProjectInputRevisionMethod(_revision_method)

        def _parse_revision_precision(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        revision_precision = _parse_revision_precision(d.pop("revision_precision", UNSET))

        def _parse_revision_round_up(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        revision_round_up = _parse_revision_round_up(d.pop("revision_round_up", UNSET))

        def _parse_round_phase_fees(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        round_phase_fees = _parse_round_phase_fees(d.pop("round_phase_fees", UNSET))

        def _parse_sage_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sage_id = _parse_sage_id(d.pop("sage_id", UNSET))

        def _parse_sales_account(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sales_account = _parse_sales_account(d.pop("sales_account", UNSET))

        def _parse_scheduling_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        scheduling_enabled = _parse_scheduling_enabled(d.pop("scheduling_enabled", UNSET))

        def _parse_show_client_vat_id(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_client_vat_id = _parse_show_client_vat_id(d.pop("show_client_vat_id", UNSET))

        def _parse_signed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        signed = _parse_signed(d.pop("signed", UNSET))

        def _parse_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        slug = _parse_slug(d.pop("slug", UNSET))

        def _parse_smtp_setting(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        smtp_setting = _parse_smtp_setting(d.pop("smtp_setting", UNSET))

        def _parse_stage(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        stage = _parse_stage(d.pop("stage", UNSET))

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

        def _parse_starts_in_future(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        starts_in_future = _parse_starts_in_future(d.pop("starts_in_future", UNSET))

        _status = d.pop("status", UNSET)
        status: ProjectInputStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ProjectInputStatus(_status)

        def _parse_surface_area(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        surface_area = _parse_surface_area(d.pop("surface_area", UNSET))

        _surface_unit = d.pop("surface_unit", UNSET)
        surface_unit: ProjectInputSurfaceUnit | Unset
        if isinstance(_surface_unit, Unset):
            surface_unit = UNSET
        else:
            surface_unit = ProjectInputSurfaceUnit(_surface_unit)

        def _parse_sync_billing_pct_with_invoicing(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        sync_billing_pct_with_invoicing = _parse_sync_billing_pct_with_invoicing(
            d.pop("sync_billing_pct_with_invoicing", UNSET)
        )

        def _parse_tasks_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        tasks_enabled = _parse_tasks_enabled(d.pop("tasks_enabled", UNSET))

        def _parse_tax_account(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tax_account = _parse_tax_account(d.pop("tax_account", UNSET))

        def _parse_tax_code(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tax_code_type_0 = []
                _tax_code_type_0 = data
                for tax_code_type_0_item_data in _tax_code_type_0:

                    def _parse_tax_code_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    tax_code_type_0_item = _parse_tax_code_type_0_item(tax_code_type_0_item_data)

                    tax_code_type_0.append(tax_code_type_0_item)

                return tax_code_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        tax_code = _parse_tax_code(d.pop("tax_code", UNSET))

        def _parse_tax_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        tax_enabled = _parse_tax_enabled(d.pop("tax_enabled", UNSET))

        def _parse_tax_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("tax_rate", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_time_in_days(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        time_in_days = _parse_time_in_days(d.pop("time_in_days", UNSET))

        def _parse_timeline_dates_validated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        timeline_dates_validated = _parse_timeline_dates_validated(
            d.pop("timeline_dates_validated", UNSET)
        )

        def _parse_total_fees(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_fees = _parse_total_fees(d.pop("total_fees", UNSET))

        def _parse_total_fees_ref(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_fees_ref = _parse_total_fees_ref(d.pop("total_fees_ref", UNSET))

        def _parse_trn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trn = _parse_trn(d.pop("trn", UNSET))

        def _parse_type_(
            data: object,
        ) -> (
            None
            | ProjectInputTypeType1
            | ProjectInputTypeType2Type1
            | ProjectInputTypeType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = ProjectInputTypeType1(data)

                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_2_type_1 = ProjectInputTypeType2Type1(data)

                return type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_3_type_1 = ProjectInputTypeType3Type1(data)

                return type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | ProjectInputTypeType1
                | ProjectInputTypeType2Type1
                | ProjectInputTypeType3Type1
                | Unset,
                data,
            )

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_use_client_codes(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_client_codes = _parse_use_client_codes(d.pop("use_client_codes", UNSET))

        def _parse_use_phase_codes(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_phase_codes = _parse_use_phase_codes(d.pop("use_phase_codes", UNSET))

        def _parse_user_planning_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        user_planning_enabled = _parse_user_planning_enabled(d.pop("user_planning_enabled", UNSET))

        def _parse_user_scheduling_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        user_scheduling_enabled = _parse_user_scheduling_enabled(
            d.pop("user_scheduling_enabled", UNSET)
        )

        def _parse_zones_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        zones_enabled = _parse_zones_enabled(d.pop("zones_enabled", UNSET))

        def _parse_zones_fees_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        zones_fees_enabled = _parse_zones_fees_enabled(d.pop("zones_fees_enabled", UNSET))

        project_input = cls(
            account_number=account_number,
            advance_payment=advance_payment,
            advance_payment_pct=advance_payment_pct,
            advanced_costs_enabled=advanced_costs_enabled,
            advanced_planning_enabled=advanced_planning_enabled,
            annex_fees=annex_fees,
            areas=areas,
            bank=bank,
            billing_is_late=billing_is_late,
            billing_method=billing_method,
            billing_option=billing_option,
            billing_planned=billing_planned,
            billing_team=billing_team,
            board_price=board_price,
            budget_calculation_method=budget_calculation_method,
            budget_synced_with_resources=budget_synced_with_resources,
            business_title=business_title,
            case_number=case_number,
            city=city,
            client=client,
            client_address=client_address,
            client_company_name=client_company_name,
            client_currency=client_currency,
            client_email=client_email,
            client_name=client_name,
            client_number=client_number,
            client_phone=client_phone,
            construction_cost=construction_cost,
            contractor_invoicing_enabled=contractor_invoicing_enabled,
            cost_budgeted=cost_budgeted,
            cost_budgeted_external=cost_budgeted_external,
            cost_budgeted_internal=cost_budgeted_internal,
            cost_budgeted_pct=cost_budgeted_pct,
            cost_external_pct_budgeted=cost_external_pct_budgeted,
            cost_internal_pct_budgeted=cost_internal_pct_budgeted,
            cost_per_surface_unit=cost_per_surface_unit,
            costs_enabled=costs_enabled,
            costs_validated=costs_validated,
            country=country,
            currency=currency,
            date_signed=date_signed,
            default_discount_pct=default_discount_pct,
            default_fee_pct=default_fee_pct,
            default_ffne_fee_pct=default_ffne_fee_pct,
            default_ffne_surface_price=default_ffne_surface_price,
            default_forecast_type=default_forecast_type,
            default_invoice_additional_text=default_invoice_additional_text,
            default_invoice_additional_text_en=default_invoice_additional_text_en,
            default_invoice_additional_text_fr=default_invoice_additional_text_fr,
            default_invoice_mission=default_invoice_mission,
            default_invoice_mission_en=default_invoice_mission_en,
            default_invoice_mission_fr=default_invoice_mission_fr,
            default_invoice_purchase_order=default_invoice_purchase_order,
            default_invoice_purchase_order_en=default_invoice_purchase_order_en,
            default_invoice_purchase_order_fr=default_invoice_purchase_order_fr,
            default_styleguide=default_styleguide,
            default_surface_price=default_surface_price,
            deliverable_tax_rates_enabled=deliverable_tax_rates_enabled,
            deliverables_enabled=deliverables_enabled,
            departments_enabled=departments_enabled,
            description=description,
            dynamic_projections_enabled=dynamic_projections_enabled,
            end_date=end_date,
            ends_in_future=ends_in_future,
            fee_project_fees_base=fee_project_fees_base,
            fees_enabled=fees_enabled,
            fees_per_surface_unit=fees_per_surface_unit,
            ffne_budget_margin=ffne_budget_margin,
            ffne_cost_is_invoiced=ffne_cost_is_invoiced,
            ffne_fees_margin=ffne_fees_margin,
            ffne_is_validated=ffne_is_validated,
            ffne_other_margin=ffne_other_margin,
            files_enabled=files_enabled,
            followup_date=followup_date,
            forecast_ruleset=forecast_ruleset,
            has_alert=has_alert,
            has_ffne=has_ffne,
            has_mockup=has_mockup,
            has_prescriptions=has_prescriptions,
            insource_margin=insource_margin,
            insource_team=insource_team,
            insourcing_month_delay=insourcing_month_delay,
            insurance=insurance,
            insurance_enabled=insurance_enabled,
            insurance_pct=insurance_pct,
            intragroup_projects_enabled=intragroup_projects_enabled,
            invoice_email_bcc=invoice_email_bcc,
            invoice_email_body=invoice_email_body,
            invoice_email_cc=invoice_email_cc,
            invoice_email_from=invoice_email_from,
            invoice_email_subject=invoice_email_subject,
            invoice_email_template=invoice_email_template,
            invoice_email_to=invoice_email_to,
            invoice_followup_template=invoice_followup_template,
            invoice_font_size=invoice_font_size,
            invoice_name_from=invoice_name_from,
            invoice_planning_is_up_to_date=invoice_planning_is_up_to_date,
            invoice_prefix=invoice_prefix,
            invoice_template=invoice_template,
            invoicing_enabled=invoicing_enabled,
            invoicing_history_enabled=invoicing_history_enabled,
            invoicing_is_up_to_date=invoicing_is_up_to_date,
            invoicing_notes=invoicing_notes,
            is_aging=is_aging,
            is_archived=is_archived,
            is_floating_rate=is_floating_rate,
            is_insourced=is_insourced,
            is_manual_probability=is_manual_probability,
            is_refused=is_refused,
            is_updating=is_updating,
            language=language,
            last_action_date=last_action_date,
            latitude=latitude,
            longitude=longitude,
            mandate_fees_enabled=mandate_fees_enabled,
            margin_budgeted=margin_budgeted,
            margin_budgeted_pct=margin_budgeted_pct,
            master=master,
            multi_payers_enabled=multi_payers_enabled,
            new_advance_coefficient=new_advance_coefficient,
            notes=notes,
            num_visits=num_visits,
            order=order,
            orgusers=orgusers,
            outsourcing_enabled=outsourcing_enabled,
            pct_doc_pricing_enabled=pct_doc_pricing_enabled,
            phases=phases,
            phases_locked=phases_locked,
            photo=photo,
            plan_code_format=plan_code_format,
            plan_mockup_independently=plan_mockup_independently,
            planning_enabled=planning_enabled,
            postal_code=postal_code,
            probability=probability,
            production_discount=production_discount,
            progress=progress,
            progress_validation_enabled=progress_validation_enabled,
            project_tags=project_tags,
            project_title=project_title,
            project_type=project_type,
            project_users=project_users,
            project_zone_fees_base=project_zone_fees_base,
            project_zone_fees_contract=project_zone_fees_contract,
            proposal_currency_rate=proposal_currency_rate,
            proposal_date=proposal_date,
            public_index_date=public_index_date,
            public_index_source=public_index_source,
            public_index_value=public_index_value,
            public_indices_enabled=public_indices_enabled,
            refused_notes=refused_notes,
            remove_advance_from_phases=remove_advance_from_phases,
            rendering_price=rendering_price,
            resources_synced_with_budget=resources_synced_with_budget,
            revenue_planning_enabled=revenue_planning_enabled,
            revision_factor1=revision_factor1,
            revision_factor2=revision_factor2,
            revision_method=revision_method,
            revision_precision=revision_precision,
            revision_round_up=revision_round_up,
            round_phase_fees=round_phase_fees,
            sage_id=sage_id,
            sales_account=sales_account,
            scheduling_enabled=scheduling_enabled,
            show_client_vat_id=show_client_vat_id,
            signed=signed,
            slug=slug,
            smtp_setting=smtp_setting,
            stage=stage,
            start_date=start_date,
            starts_in_future=starts_in_future,
            status=status,
            surface_area=surface_area,
            surface_unit=surface_unit,
            sync_billing_pct_with_invoicing=sync_billing_pct_with_invoicing,
            tasks_enabled=tasks_enabled,
            tax_account=tax_account,
            tax_code=tax_code,
            tax_enabled=tax_enabled,
            tax_rate=tax_rate,
            team=team,
            time_in_days=time_in_days,
            timeline_dates_validated=timeline_dates_validated,
            total_fees=total_fees,
            total_fees_ref=total_fees_ref,
            trn=trn,
            type_=type_,
            use_client_codes=use_client_codes,
            use_phase_codes=use_phase_codes,
            user_planning_enabled=user_planning_enabled,
            user_scheduling_enabled=user_scheduling_enabled,
            zones_enabled=zones_enabled,
            zones_fees_enabled=zones_fees_enabled,
        )

        project_input.additional_properties = d
        return project_input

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
