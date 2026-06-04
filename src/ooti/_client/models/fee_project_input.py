from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fee_project_input_calculation_method import FeeProjectInputCalculationMethod
from ..types import UNSET, Unset

T = TypeVar("T", bound="FeeProjectInput")


@_attrs_define
class FeeProjectInput:
    """
    Attributes:
        id (int | None | Unset):
        master (int | None | Unset):
        advance_payment_pct (float | None | Unset):
        advance_payment (float | None | Unset):
        calculation_method (FeeProjectInputCalculationMethod | Unset): * `manual` - Coûts
            * `fees` - Honoraires
            * `zones` - Zones
            * `hours` - Temps
            * `scheduling` - Planification des ressources
            * `cost_brackets` - Tranches de coûts
        co_contractors_enabled (bool | None | Unset):
        cost (float | None | Unset):
        cost_per_surface_unit (float | None | Unset):
        date_signed (datetime.date | None | Unset):
        default_surface_price (None | str | Unset):
        description (None | str | Unset):
        discount (float | None | Unset):
        discount_pct (float | None | Unset):
        fees_base (float | None | Unset):
        fees_contract (float | None | Unset):
        fee_pct (float | None | Unset):
        fees_per_surface_unit (float | None | Unset):
        has_mockup (bool | None | Unset):
        insurance (float | None | Unset):
        insurance_pct (float | None | Unset):
        is_archived (bool | None | Unset):
        is_signed (bool | None | Unset):
        is_validated (bool | None | Unset):
        mandate_fees_enabled (bool | None | Unset):
        order (int | None | Unset):
        rendering_price (None | str | Unset):
        subcontractors_enabled (bool | None | Unset):
        surface_area (float | None | Unset):
        title (None | str | Unset):
        title_en (None | str | Unset):
        title_fr (None | str | Unset):
        total_advance_payment (float | None | Unset):
        total_advance_payment_pct (None | str | Unset):
        zone_fees_base (float | None | Unset):
        zone_fees_contract (float | None | Unset):
        board_price (None | str | Unset):
    """

    id: int | None | Unset = UNSET
    master: int | None | Unset = UNSET
    advance_payment_pct: float | None | Unset = UNSET
    advance_payment: float | None | Unset = UNSET
    calculation_method: FeeProjectInputCalculationMethod | Unset = UNSET
    co_contractors_enabled: bool | None | Unset = UNSET
    cost: float | None | Unset = UNSET
    cost_per_surface_unit: float | None | Unset = UNSET
    date_signed: datetime.date | None | Unset = UNSET
    default_surface_price: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    discount: float | None | Unset = UNSET
    discount_pct: float | None | Unset = UNSET
    fees_base: float | None | Unset = UNSET
    fees_contract: float | None | Unset = UNSET
    fee_pct: float | None | Unset = UNSET
    fees_per_surface_unit: float | None | Unset = UNSET
    has_mockup: bool | None | Unset = UNSET
    insurance: float | None | Unset = UNSET
    insurance_pct: float | None | Unset = UNSET
    is_archived: bool | None | Unset = UNSET
    is_signed: bool | None | Unset = UNSET
    is_validated: bool | None | Unset = UNSET
    mandate_fees_enabled: bool | None | Unset = UNSET
    order: int | None | Unset = UNSET
    rendering_price: None | str | Unset = UNSET
    subcontractors_enabled: bool | None | Unset = UNSET
    surface_area: float | None | Unset = UNSET
    title: None | str | Unset = UNSET
    title_en: None | str | Unset = UNSET
    title_fr: None | str | Unset = UNSET
    total_advance_payment: float | None | Unset = UNSET
    total_advance_payment_pct: None | str | Unset = UNSET
    zone_fees_base: float | None | Unset = UNSET
    zone_fees_contract: float | None | Unset = UNSET
    board_price: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        master: int | None | Unset
        if isinstance(self.master, Unset):
            master = UNSET
        else:
            master = self.master

        advance_payment_pct: float | None | Unset
        if isinstance(self.advance_payment_pct, Unset):
            advance_payment_pct = UNSET
        else:
            advance_payment_pct = self.advance_payment_pct

        advance_payment: float | None | Unset
        if isinstance(self.advance_payment, Unset):
            advance_payment = UNSET
        else:
            advance_payment = self.advance_payment

        calculation_method: str | Unset = UNSET
        if not isinstance(self.calculation_method, Unset):
            calculation_method = self.calculation_method.value

        co_contractors_enabled: bool | None | Unset
        if isinstance(self.co_contractors_enabled, Unset):
            co_contractors_enabled = UNSET
        else:
            co_contractors_enabled = self.co_contractors_enabled

        cost: float | None | Unset
        if isinstance(self.cost, Unset):
            cost = UNSET
        else:
            cost = self.cost

        cost_per_surface_unit: float | None | Unset
        if isinstance(self.cost_per_surface_unit, Unset):
            cost_per_surface_unit = UNSET
        else:
            cost_per_surface_unit = self.cost_per_surface_unit

        date_signed: None | str | Unset
        if isinstance(self.date_signed, Unset):
            date_signed = UNSET
        elif isinstance(self.date_signed, datetime.date):
            date_signed = self.date_signed.isoformat()
        else:
            date_signed = self.date_signed

        default_surface_price: None | str | Unset
        if isinstance(self.default_surface_price, Unset):
            default_surface_price = UNSET
        else:
            default_surface_price = self.default_surface_price

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        discount: float | None | Unset
        if isinstance(self.discount, Unset):
            discount = UNSET
        else:
            discount = self.discount

        discount_pct: float | None | Unset
        if isinstance(self.discount_pct, Unset):
            discount_pct = UNSET
        else:
            discount_pct = self.discount_pct

        fees_base: float | None | Unset
        if isinstance(self.fees_base, Unset):
            fees_base = UNSET
        else:
            fees_base = self.fees_base

        fees_contract: float | None | Unset
        if isinstance(self.fees_contract, Unset):
            fees_contract = UNSET
        else:
            fees_contract = self.fees_contract

        fee_pct: float | None | Unset
        if isinstance(self.fee_pct, Unset):
            fee_pct = UNSET
        else:
            fee_pct = self.fee_pct

        fees_per_surface_unit: float | None | Unset
        if isinstance(self.fees_per_surface_unit, Unset):
            fees_per_surface_unit = UNSET
        else:
            fees_per_surface_unit = self.fees_per_surface_unit

        has_mockup: bool | None | Unset
        if isinstance(self.has_mockup, Unset):
            has_mockup = UNSET
        else:
            has_mockup = self.has_mockup

        insurance: float | None | Unset
        if isinstance(self.insurance, Unset):
            insurance = UNSET
        else:
            insurance = self.insurance

        insurance_pct: float | None | Unset
        if isinstance(self.insurance_pct, Unset):
            insurance_pct = UNSET
        else:
            insurance_pct = self.insurance_pct

        is_archived: bool | None | Unset
        if isinstance(self.is_archived, Unset):
            is_archived = UNSET
        else:
            is_archived = self.is_archived

        is_signed: bool | None | Unset
        if isinstance(self.is_signed, Unset):
            is_signed = UNSET
        else:
            is_signed = self.is_signed

        is_validated: bool | None | Unset
        if isinstance(self.is_validated, Unset):
            is_validated = UNSET
        else:
            is_validated = self.is_validated

        mandate_fees_enabled: bool | None | Unset
        if isinstance(self.mandate_fees_enabled, Unset):
            mandate_fees_enabled = UNSET
        else:
            mandate_fees_enabled = self.mandate_fees_enabled

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        rendering_price: None | str | Unset
        if isinstance(self.rendering_price, Unset):
            rendering_price = UNSET
        else:
            rendering_price = self.rendering_price

        subcontractors_enabled: bool | None | Unset
        if isinstance(self.subcontractors_enabled, Unset):
            subcontractors_enabled = UNSET
        else:
            subcontractors_enabled = self.subcontractors_enabled

        surface_area: float | None | Unset
        if isinstance(self.surface_area, Unset):
            surface_area = UNSET
        else:
            surface_area = self.surface_area

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        title_en: None | str | Unset
        if isinstance(self.title_en, Unset):
            title_en = UNSET
        else:
            title_en = self.title_en

        title_fr: None | str | Unset
        if isinstance(self.title_fr, Unset):
            title_fr = UNSET
        else:
            title_fr = self.title_fr

        total_advance_payment: float | None | Unset
        if isinstance(self.total_advance_payment, Unset):
            total_advance_payment = UNSET
        else:
            total_advance_payment = self.total_advance_payment

        total_advance_payment_pct: None | str | Unset
        if isinstance(self.total_advance_payment_pct, Unset):
            total_advance_payment_pct = UNSET
        else:
            total_advance_payment_pct = self.total_advance_payment_pct

        zone_fees_base: float | None | Unset
        if isinstance(self.zone_fees_base, Unset):
            zone_fees_base = UNSET
        else:
            zone_fees_base = self.zone_fees_base

        zone_fees_contract: float | None | Unset
        if isinstance(self.zone_fees_contract, Unset):
            zone_fees_contract = UNSET
        else:
            zone_fees_contract = self.zone_fees_contract

        board_price: None | str | Unset
        if isinstance(self.board_price, Unset):
            board_price = UNSET
        else:
            board_price = self.board_price

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if master is not UNSET:
            field_dict["master"] = master
        if advance_payment_pct is not UNSET:
            field_dict["advance_payment_pct"] = advance_payment_pct
        if advance_payment is not UNSET:
            field_dict["advance_payment"] = advance_payment
        if calculation_method is not UNSET:
            field_dict["calculation_method"] = calculation_method
        if co_contractors_enabled is not UNSET:
            field_dict["co_contractors_enabled"] = co_contractors_enabled
        if cost is not UNSET:
            field_dict["cost"] = cost
        if cost_per_surface_unit is not UNSET:
            field_dict["cost_per_surface_unit"] = cost_per_surface_unit
        if date_signed is not UNSET:
            field_dict["date_signed"] = date_signed
        if default_surface_price is not UNSET:
            field_dict["default_surface_price"] = default_surface_price
        if description is not UNSET:
            field_dict["description"] = description
        if discount is not UNSET:
            field_dict["discount"] = discount
        if discount_pct is not UNSET:
            field_dict["discount_pct"] = discount_pct
        if fees_base is not UNSET:
            field_dict["fees_base"] = fees_base
        if fees_contract is not UNSET:
            field_dict["fees_contract"] = fees_contract
        if fee_pct is not UNSET:
            field_dict["fee_pct"] = fee_pct
        if fees_per_surface_unit is not UNSET:
            field_dict["fees_per_surface_unit"] = fees_per_surface_unit
        if has_mockup is not UNSET:
            field_dict["has_mockup"] = has_mockup
        if insurance is not UNSET:
            field_dict["insurance"] = insurance
        if insurance_pct is not UNSET:
            field_dict["insurance_pct"] = insurance_pct
        if is_archived is not UNSET:
            field_dict["is_archived"] = is_archived
        if is_signed is not UNSET:
            field_dict["is_signed"] = is_signed
        if is_validated is not UNSET:
            field_dict["is_validated"] = is_validated
        if mandate_fees_enabled is not UNSET:
            field_dict["mandate_fees_enabled"] = mandate_fees_enabled
        if order is not UNSET:
            field_dict["order"] = order
        if rendering_price is not UNSET:
            field_dict["rendering_price"] = rendering_price
        if subcontractors_enabled is not UNSET:
            field_dict["subcontractors_enabled"] = subcontractors_enabled
        if surface_area is not UNSET:
            field_dict["surface_area"] = surface_area
        if title is not UNSET:
            field_dict["title"] = title
        if title_en is not UNSET:
            field_dict["title_en"] = title_en
        if title_fr is not UNSET:
            field_dict["title_fr"] = title_fr
        if total_advance_payment is not UNSET:
            field_dict["total_advance_payment"] = total_advance_payment
        if total_advance_payment_pct is not UNSET:
            field_dict["total_advance_payment_pct"] = total_advance_payment_pct
        if zone_fees_base is not UNSET:
            field_dict["zone_fees_base"] = zone_fees_base
        if zone_fees_contract is not UNSET:
            field_dict["zone_fees_contract"] = zone_fees_contract
        if board_price is not UNSET:
            field_dict["board_price"] = board_price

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

        def _parse_master(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        master = _parse_master(d.pop("master", UNSET))

        def _parse_advance_payment_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        advance_payment_pct = _parse_advance_payment_pct(d.pop("advance_payment_pct", UNSET))

        def _parse_advance_payment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        advance_payment = _parse_advance_payment(d.pop("advance_payment", UNSET))

        _calculation_method = d.pop("calculation_method", UNSET)
        calculation_method: FeeProjectInputCalculationMethod | Unset
        if isinstance(_calculation_method, Unset):
            calculation_method = UNSET
        else:
            calculation_method = FeeProjectInputCalculationMethod(_calculation_method)

        def _parse_co_contractors_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        co_contractors_enabled = _parse_co_contractors_enabled(
            d.pop("co_contractors_enabled", UNSET)
        )

        def _parse_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost = _parse_cost(d.pop("cost", UNSET))

        def _parse_cost_per_surface_unit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_per_surface_unit = _parse_cost_per_surface_unit(d.pop("cost_per_surface_unit", UNSET))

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

        def _parse_default_surface_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_surface_price = _parse_default_surface_price(d.pop("default_surface_price", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_discount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount = _parse_discount(d.pop("discount", UNSET))

        def _parse_discount_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_pct = _parse_discount_pct(d.pop("discount_pct", UNSET))

        def _parse_fees_base(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fees_base = _parse_fees_base(d.pop("fees_base", UNSET))

        def _parse_fees_contract(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fees_contract = _parse_fees_contract(d.pop("fees_contract", UNSET))

        def _parse_fee_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fee_pct = _parse_fee_pct(d.pop("fee_pct", UNSET))

        def _parse_fees_per_surface_unit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        fees_per_surface_unit = _parse_fees_per_surface_unit(d.pop("fees_per_surface_unit", UNSET))

        def _parse_has_mockup(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_mockup = _parse_has_mockup(d.pop("has_mockup", UNSET))

        def _parse_insurance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        insurance = _parse_insurance(d.pop("insurance", UNSET))

        def _parse_insurance_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        insurance_pct = _parse_insurance_pct(d.pop("insurance_pct", UNSET))

        def _parse_is_archived(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_archived = _parse_is_archived(d.pop("is_archived", UNSET))

        def _parse_is_signed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_signed = _parse_is_signed(d.pop("is_signed", UNSET))

        def _parse_is_validated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_validated = _parse_is_validated(d.pop("is_validated", UNSET))

        def _parse_mandate_fees_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        mandate_fees_enabled = _parse_mandate_fees_enabled(d.pop("mandate_fees_enabled", UNSET))

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_rendering_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rendering_price = _parse_rendering_price(d.pop("rendering_price", UNSET))

        def _parse_subcontractors_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        subcontractors_enabled = _parse_subcontractors_enabled(
            d.pop("subcontractors_enabled", UNSET)
        )

        def _parse_surface_area(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        surface_area = _parse_surface_area(d.pop("surface_area", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_title_en(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title_en = _parse_title_en(d.pop("title_en", UNSET))

        def _parse_title_fr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title_fr = _parse_title_fr(d.pop("title_fr", UNSET))

        def _parse_total_advance_payment(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_advance_payment = _parse_total_advance_payment(d.pop("total_advance_payment", UNSET))

        def _parse_total_advance_payment_pct(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_advance_payment_pct = _parse_total_advance_payment_pct(
            d.pop("total_advance_payment_pct", UNSET)
        )

        def _parse_zone_fees_base(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        zone_fees_base = _parse_zone_fees_base(d.pop("zone_fees_base", UNSET))

        def _parse_zone_fees_contract(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        zone_fees_contract = _parse_zone_fees_contract(d.pop("zone_fees_contract", UNSET))

        def _parse_board_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        board_price = _parse_board_price(d.pop("board_price", UNSET))

        fee_project_input = cls(
            id=id,
            master=master,
            advance_payment_pct=advance_payment_pct,
            advance_payment=advance_payment,
            calculation_method=calculation_method,
            co_contractors_enabled=co_contractors_enabled,
            cost=cost,
            cost_per_surface_unit=cost_per_surface_unit,
            date_signed=date_signed,
            default_surface_price=default_surface_price,
            description=description,
            discount=discount,
            discount_pct=discount_pct,
            fees_base=fees_base,
            fees_contract=fees_contract,
            fee_pct=fee_pct,
            fees_per_surface_unit=fees_per_surface_unit,
            has_mockup=has_mockup,
            insurance=insurance,
            insurance_pct=insurance_pct,
            is_archived=is_archived,
            is_signed=is_signed,
            is_validated=is_validated,
            mandate_fees_enabled=mandate_fees_enabled,
            order=order,
            rendering_price=rendering_price,
            subcontractors_enabled=subcontractors_enabled,
            surface_area=surface_area,
            title=title,
            title_en=title_en,
            title_fr=title_fr,
            total_advance_payment=total_advance_payment,
            total_advance_payment_pct=total_advance_payment_pct,
            zone_fees_base=zone_fees_base,
            zone_fees_contract=zone_fees_contract,
            board_price=board_price,
        )

        fee_project_input.additional_properties = d
        return fee_project_input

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
