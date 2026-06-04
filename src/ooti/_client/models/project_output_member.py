from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_output_member_country import ProjectOutputMemberCountry
from ..models.project_output_member_project_type import ProjectOutputMemberProjectType
from ..models.project_output_member_status import ProjectOutputMemberStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectOutputMember")


@_attrs_define
class ProjectOutputMember:
    """lowest permission serializer

    Attributes:
        absolute_url (None | str | Unset):
        api_url (None | str | Unset):
        billing_team (int | None | Unset):
        case_number (None | str | Unset):
        city (None | str | Unset):
        client (int | None | Unset):
        client_address (None | str | Unset):
        client_company_name (None | str | Unset):
        client_display (None | str | Unset):
        client_email (None | str | Unset):
        client_name (None | str | Unset):
        comments_count (None | str | Unset):
        costs_enabled (bool | None | Unset):
        country (ProjectOutputMemberCountry | Unset): * `AF` - Afghanistan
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
        country_display (None | str | Unset):
        currency (int | None | Unset):
        currency_display (None | str | Unset):
        custom_fields (None | str | Unset):
        default_styleguide (int | None | Unset):
        detail_url (None | str | Unset):
        display (None | str | Unset):
        duration (None | str | Unset):
        end_date (datetime.date | None | Unset):
        favorite_users (list[int | None] | None | Unset):
        has_ffne (bool | None | Unset):
        id (int | None | Unset):
        last_action_date (datetime.date | None | Unset):
        latitude (float | None | Unset):
        longitude (float | None | Unset):
        notes (None | str | Unset):
        photo (None | str | Unset):
        progress (float | None | Unset):
        progress_billed (None | str | Unset):
        project_tag_details (None | str | Unset):
        project_tags (list[int | None] | None | Unset):
        project_title (None | str | Unset):
        project_type (ProjectOutputMemberProjectType | Unset): * `residential` - Architecture résidentielle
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
        signed (bool | None | Unset):
        start_date (datetime.date | None | Unset):
        status (ProjectOutputMemberStatus | Unset): * `prospect` - Prospect
            * `refused` - Refusé
            * `commercial` - Commercial
            * `signed` - Signé
            * `hold` - En attente
            * `completed` - Terminé
            * `paid` - Payé
            * `litigious` - Litigieux
            * `archived` - Archivé
        status_display (None | str | Unset):
        surface_area (float | None | Unset):
        team (int | None | Unset):
        team_country_flag (None | str | Unset):
        team_display (None | str | Unset):
        time_in_days (bool | None | Unset):
        timeline_dates_validated (bool | None | Unset):
        departments_enabled (bool | None | Unset):
        zones_enabled (bool | None | Unset):
        deliverables_enabled (bool | None | Unset):
    """

    absolute_url: None | str | Unset = UNSET
    api_url: None | str | Unset = UNSET
    billing_team: int | None | Unset = UNSET
    case_number: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    client: int | None | Unset = UNSET
    client_address: None | str | Unset = UNSET
    client_company_name: None | str | Unset = UNSET
    client_display: None | str | Unset = UNSET
    client_email: None | str | Unset = UNSET
    client_name: None | str | Unset = UNSET
    comments_count: None | str | Unset = UNSET
    costs_enabled: bool | None | Unset = UNSET
    country: ProjectOutputMemberCountry | Unset = UNSET
    country_display: None | str | Unset = UNSET
    currency: int | None | Unset = UNSET
    currency_display: None | str | Unset = UNSET
    custom_fields: None | str | Unset = UNSET
    default_styleguide: int | None | Unset = UNSET
    detail_url: None | str | Unset = UNSET
    display: None | str | Unset = UNSET
    duration: None | str | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    favorite_users: list[int | None] | None | Unset = UNSET
    has_ffne: bool | None | Unset = UNSET
    id: int | None | Unset = UNSET
    last_action_date: datetime.date | None | Unset = UNSET
    latitude: float | None | Unset = UNSET
    longitude: float | None | Unset = UNSET
    notes: None | str | Unset = UNSET
    photo: None | str | Unset = UNSET
    progress: float | None | Unset = UNSET
    progress_billed: None | str | Unset = UNSET
    project_tag_details: None | str | Unset = UNSET
    project_tags: list[int | None] | None | Unset = UNSET
    project_title: None | str | Unset = UNSET
    project_type: ProjectOutputMemberProjectType | Unset = UNSET
    signed: bool | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    status: ProjectOutputMemberStatus | Unset = UNSET
    status_display: None | str | Unset = UNSET
    surface_area: float | None | Unset = UNSET
    team: int | None | Unset = UNSET
    team_country_flag: None | str | Unset = UNSET
    team_display: None | str | Unset = UNSET
    time_in_days: bool | None | Unset = UNSET
    timeline_dates_validated: bool | None | Unset = UNSET
    departments_enabled: bool | None | Unset = UNSET
    zones_enabled: bool | None | Unset = UNSET
    deliverables_enabled: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        billing_team: int | None | Unset
        if isinstance(self.billing_team, Unset):
            billing_team = UNSET
        else:
            billing_team = self.billing_team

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

        client_display: None | str | Unset
        if isinstance(self.client_display, Unset):
            client_display = UNSET
        else:
            client_display = self.client_display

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

        comments_count: None | str | Unset
        if isinstance(self.comments_count, Unset):
            comments_count = UNSET
        else:
            comments_count = self.comments_count

        costs_enabled: bool | None | Unset
        if isinstance(self.costs_enabled, Unset):
            costs_enabled = UNSET
        else:
            costs_enabled = self.costs_enabled

        country: str | Unset = UNSET
        if not isinstance(self.country, Unset):
            country = self.country.value

        country_display: None | str | Unset
        if isinstance(self.country_display, Unset):
            country_display = UNSET
        else:
            country_display = self.country_display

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

        custom_fields: None | str | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = self.custom_fields

        default_styleguide: int | None | Unset
        if isinstance(self.default_styleguide, Unset):
            default_styleguide = UNSET
        else:
            default_styleguide = self.default_styleguide

        detail_url: None | str | Unset
        if isinstance(self.detail_url, Unset):
            detail_url = UNSET
        else:
            detail_url = self.detail_url

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        duration: None | str | Unset
        if isinstance(self.duration, Unset):
            duration = UNSET
        else:
            duration = self.duration

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        favorite_users: list[int | None] | None | Unset
        if isinstance(self.favorite_users, Unset):
            favorite_users = UNSET
        elif isinstance(self.favorite_users, list):
            favorite_users = []
            for favorite_users_type_0_item_data in self.favorite_users:
                favorite_users_type_0_item: int | None
                favorite_users_type_0_item = favorite_users_type_0_item_data
                favorite_users.append(favorite_users_type_0_item)

        else:
            favorite_users = self.favorite_users

        has_ffne: bool | None | Unset
        if isinstance(self.has_ffne, Unset):
            has_ffne = UNSET
        else:
            has_ffne = self.has_ffne

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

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

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        photo: None | str | Unset
        if isinstance(self.photo, Unset):
            photo = UNSET
        else:
            photo = self.photo

        progress: float | None | Unset
        if isinstance(self.progress, Unset):
            progress = UNSET
        else:
            progress = self.progress

        progress_billed: None | str | Unset
        if isinstance(self.progress_billed, Unset):
            progress_billed = UNSET
        else:
            progress_billed = self.progress_billed

        project_tag_details: None | str | Unset
        if isinstance(self.project_tag_details, Unset):
            project_tag_details = UNSET
        else:
            project_tag_details = self.project_tag_details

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

        signed: bool | None | Unset
        if isinstance(self.signed, Unset):
            signed = UNSET
        else:
            signed = self.signed

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        status_display: None | str | Unset
        if isinstance(self.status_display, Unset):
            status_display = UNSET
        else:
            status_display = self.status_display

        surface_area: float | None | Unset
        if isinstance(self.surface_area, Unset):
            surface_area = UNSET
        else:
            surface_area = self.surface_area

        team: int | None | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        team_country_flag: None | str | Unset
        if isinstance(self.team_country_flag, Unset):
            team_country_flag = UNSET
        else:
            team_country_flag = self.team_country_flag

        team_display: None | str | Unset
        if isinstance(self.team_display, Unset):
            team_display = UNSET
        else:
            team_display = self.team_display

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

        departments_enabled: bool | None | Unset
        if isinstance(self.departments_enabled, Unset):
            departments_enabled = UNSET
        else:
            departments_enabled = self.departments_enabled

        zones_enabled: bool | None | Unset
        if isinstance(self.zones_enabled, Unset):
            zones_enabled = UNSET
        else:
            zones_enabled = self.zones_enabled

        deliverables_enabled: bool | None | Unset
        if isinstance(self.deliverables_enabled, Unset):
            deliverables_enabled = UNSET
        else:
            deliverables_enabled = self.deliverables_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if absolute_url is not UNSET:
            field_dict["absolute_url"] = absolute_url
        if api_url is not UNSET:
            field_dict["api_url"] = api_url
        if billing_team is not UNSET:
            field_dict["billing_team"] = billing_team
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
        if client_display is not UNSET:
            field_dict["client_display"] = client_display
        if client_email is not UNSET:
            field_dict["client_email"] = client_email
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if comments_count is not UNSET:
            field_dict["comments_count"] = comments_count
        if costs_enabled is not UNSET:
            field_dict["costs_enabled"] = costs_enabled
        if country is not UNSET:
            field_dict["country"] = country
        if country_display is not UNSET:
            field_dict["country_display"] = country_display
        if currency is not UNSET:
            field_dict["currency"] = currency
        if currency_display is not UNSET:
            field_dict["currency_display"] = currency_display
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if default_styleguide is not UNSET:
            field_dict["default_styleguide"] = default_styleguide
        if detail_url is not UNSET:
            field_dict["detail_url"] = detail_url
        if display is not UNSET:
            field_dict["display"] = display
        if duration is not UNSET:
            field_dict["duration"] = duration
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if favorite_users is not UNSET:
            field_dict["favorite_users"] = favorite_users
        if has_ffne is not UNSET:
            field_dict["has_ffne"] = has_ffne
        if id is not UNSET:
            field_dict["id"] = id
        if last_action_date is not UNSET:
            field_dict["last_action_date"] = last_action_date
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if notes is not UNSET:
            field_dict["notes"] = notes
        if photo is not UNSET:
            field_dict["photo"] = photo
        if progress is not UNSET:
            field_dict["progress"] = progress
        if progress_billed is not UNSET:
            field_dict["progress_billed"] = progress_billed
        if project_tag_details is not UNSET:
            field_dict["project_tag_details"] = project_tag_details
        if project_tags is not UNSET:
            field_dict["project_tags"] = project_tags
        if project_title is not UNSET:
            field_dict["project_title"] = project_title
        if project_type is not UNSET:
            field_dict["project_type"] = project_type
        if signed is not UNSET:
            field_dict["signed"] = signed
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if status is not UNSET:
            field_dict["status"] = status
        if status_display is not UNSET:
            field_dict["status_display"] = status_display
        if surface_area is not UNSET:
            field_dict["surface_area"] = surface_area
        if team is not UNSET:
            field_dict["team"] = team
        if team_country_flag is not UNSET:
            field_dict["team_country_flag"] = team_country_flag
        if team_display is not UNSET:
            field_dict["team_display"] = team_display
        if time_in_days is not UNSET:
            field_dict["time_in_days"] = time_in_days
        if timeline_dates_validated is not UNSET:
            field_dict["timeline_dates_validated"] = timeline_dates_validated
        if departments_enabled is not UNSET:
            field_dict["departments_enabled"] = departments_enabled
        if zones_enabled is not UNSET:
            field_dict["zones_enabled"] = zones_enabled
        if deliverables_enabled is not UNSET:
            field_dict["deliverables_enabled"] = deliverables_enabled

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

        def _parse_api_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_url = _parse_api_url(d.pop("api_url", UNSET))

        def _parse_billing_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        billing_team = _parse_billing_team(d.pop("billing_team", UNSET))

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

        def _parse_client_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_display = _parse_client_display(d.pop("client_display", UNSET))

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

        def _parse_comments_count(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments_count = _parse_comments_count(d.pop("comments_count", UNSET))

        def _parse_costs_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        costs_enabled = _parse_costs_enabled(d.pop("costs_enabled", UNSET))

        _country = d.pop("country", UNSET)
        country: ProjectOutputMemberCountry | Unset
        if isinstance(_country, Unset):
            country = UNSET
        else:
            country = ProjectOutputMemberCountry(_country)

        def _parse_country_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country_display = _parse_country_display(d.pop("country_display", UNSET))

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

        def _parse_custom_fields(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("custom_fields", UNSET))

        def _parse_default_styleguide(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_styleguide = _parse_default_styleguide(d.pop("default_styleguide", UNSET))

        def _parse_detail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail_url = _parse_detail_url(d.pop("detail_url", UNSET))

        def _parse_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_duration(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        duration = _parse_duration(d.pop("duration", UNSET))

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

        def _parse_favorite_users(data: object) -> list[int | None] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                favorite_users_type_0 = []
                _favorite_users_type_0 = data
                for favorite_users_type_0_item_data in _favorite_users_type_0:

                    def _parse_favorite_users_type_0_item(data: object) -> int | None:
                        if data is None:
                            return data
                        return cast(int | None, data)

                    favorite_users_type_0_item = _parse_favorite_users_type_0_item(
                        favorite_users_type_0_item_data
                    )

                    favorite_users_type_0.append(favorite_users_type_0_item)

                return favorite_users_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | None] | None | Unset, data)

        favorite_users = _parse_favorite_users(d.pop("favorite_users", UNSET))

        def _parse_has_ffne(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_ffne = _parse_has_ffne(d.pop("has_ffne", UNSET))

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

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

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        def _parse_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo = _parse_photo(d.pop("photo", UNSET))

        def _parse_progress(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        progress = _parse_progress(d.pop("progress", UNSET))

        def _parse_progress_billed(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        progress_billed = _parse_progress_billed(d.pop("progress_billed", UNSET))

        def _parse_project_tag_details(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_tag_details = _parse_project_tag_details(d.pop("project_tag_details", UNSET))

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
        project_type: ProjectOutputMemberProjectType | Unset
        if isinstance(_project_type, Unset):
            project_type = UNSET
        else:
            project_type = ProjectOutputMemberProjectType(_project_type)

        def _parse_signed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        signed = _parse_signed(d.pop("signed", UNSET))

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

        _status = d.pop("status", UNSET)
        status: ProjectOutputMemberStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ProjectOutputMemberStatus(_status)

        def _parse_status_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_display = _parse_status_display(d.pop("status_display", UNSET))

        def _parse_surface_area(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        surface_area = _parse_surface_area(d.pop("surface_area", UNSET))

        def _parse_team(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_team_country_flag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_country_flag = _parse_team_country_flag(d.pop("team_country_flag", UNSET))

        def _parse_team_display(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_display = _parse_team_display(d.pop("team_display", UNSET))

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

        def _parse_departments_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        departments_enabled = _parse_departments_enabled(d.pop("departments_enabled", UNSET))

        def _parse_zones_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        zones_enabled = _parse_zones_enabled(d.pop("zones_enabled", UNSET))

        def _parse_deliverables_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        deliverables_enabled = _parse_deliverables_enabled(d.pop("deliverables_enabled", UNSET))

        project_output_member = cls(
            absolute_url=absolute_url,
            api_url=api_url,
            billing_team=billing_team,
            case_number=case_number,
            city=city,
            client=client,
            client_address=client_address,
            client_company_name=client_company_name,
            client_display=client_display,
            client_email=client_email,
            client_name=client_name,
            comments_count=comments_count,
            costs_enabled=costs_enabled,
            country=country,
            country_display=country_display,
            currency=currency,
            currency_display=currency_display,
            custom_fields=custom_fields,
            default_styleguide=default_styleguide,
            detail_url=detail_url,
            display=display,
            duration=duration,
            end_date=end_date,
            favorite_users=favorite_users,
            has_ffne=has_ffne,
            id=id,
            last_action_date=last_action_date,
            latitude=latitude,
            longitude=longitude,
            notes=notes,
            photo=photo,
            progress=progress,
            progress_billed=progress_billed,
            project_tag_details=project_tag_details,
            project_tags=project_tags,
            project_title=project_title,
            project_type=project_type,
            signed=signed,
            start_date=start_date,
            status=status,
            status_display=status_display,
            surface_area=surface_area,
            team=team,
            team_country_flag=team_country_flag,
            team_display=team_display,
            time_in_days=time_in_days,
            timeline_dates_validated=timeline_dates_validated,
            departments_enabled=departments_enabled,
            zones_enabled=zones_enabled,
            deliverables_enabled=deliverables_enabled,
        )

        project_output_member.additional_properties = d
        return project_output_member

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
