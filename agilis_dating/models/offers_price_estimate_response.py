from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OffersPriceEstimateResponse(SdkBaseModel):
    """Also documented:

    - ``spending_limit``: LIVE keys only, and only when ``estimated_cost`` would go over one of your organisation's
        spending limits: ``message`` plus the same fields as ``limit`` in ``E17``. Creating this Offer would be refused
        with ``E17``."""

    return_code: Optional[str] = UNSET
    price_estimate: Optional[int] = UNSET
    """Size of the offer in **Ad Units**. Not money."""

    matching_users: Optional[int] = UNSET
    """Agilis users the offer would reach. ``0`` means it cannot be created as specified: widen the radius or broaden
    the targeting."""

    ad_units: Optional[int] = UNSET
    """The same figure, under a clearer name. ``price_estimate`` is kept for existing integrations."""

    ad_unit_price: Optional[float] = UNSET
    """Price of one Ad Unit in ``currency``, to 6 decimal places: £0.001 × the day's European Central Bank rate."""

    estimated_cost: Optional[float] = UNSET
    """**The money the offer will cost.** Compare this with your balance."""

    currency: Optional[str] = UNSET
    """Your organisation's billing currency."""

    exchange_rate_per_gbp: Optional[int] = UNSET
    """The rate used, per pound sterling. ``1`` for GBP."""

    exchange_rate_date: Optional[Any] = UNSET
    """The rate's date (``YYYY-MM-DD``); ``null`` for GBP."""


class OffersPriceEstimateResponseDict(TypedDict):
    return_code: NotRequired[str]
    price_estimate: NotRequired[int]
    matching_users: NotRequired[int]
    ad_units: NotRequired[int]
    ad_unit_price: NotRequired[float]
    estimated_cost: NotRequired[float]
    currency: NotRequired[str]
    exchange_rate_per_gbp: NotRequired[int]
    exchange_rate_date: NotRequired[Any]
