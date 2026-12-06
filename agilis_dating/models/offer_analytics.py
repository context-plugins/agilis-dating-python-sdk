from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .by_day import ByDay, ByDayDict
from .demographics import Demographics, DemographicsDict
from .enums.interval import IntervalOrStr
from .metrics_agilis_advertising_rest_api_offers import (
    MetricsAgilisAdvertisingRestApiOffers,
    MetricsAgilisAdvertisingRestApiOffersDict,
)


class OfferAnalytics(SdkBaseModel):
    """The results of one Offer over a period: views and clicks in total, for each day, and by age group and gender,
    with groups of fewer than 5 hidden to protect members."""

    offer_id: Optional[int] = UNSET
    interval: Optional[IntervalOrStr] = UNSET
    start_datetime: OptionalNullable[str] = UNSET
    """When the offer starts."""

    end_datetime: OptionalNullable[str] = UNSET
    """When the offer ends."""

    status: Optional[str] = UNSET
    """Awaiting Payment, Active, Paused or Ended."""

    metrics: Optional[MetricsAgilisAdvertisingRestApiOffers] = UNSET
    """Views and clicks in the period. A view is a time a member opened your offer; a click is a time a member selected
    its button, whatever its wording. A member who does either twice counts twice."""

    time_zone: Optional[str] = UNSET
    """The time zone the days in ``by_day`` are in: the time zone of the account that owns the API key, as set in the Ad
    Portal (``"Europe/London"`` when none is set). Days follow the local clock, including when the clocks change."""

    by_day: Optional[list[ByDay]] = UNSET
    """One entry per calendar day in ``time_zone`` that the period touches, oldest first, ending today, with days that
    had no views or clicks included as ``0``. The first day holds only the part of it inside the period, and today only
    the part so far, so the entries always add up to ``metrics``. Because the period runs back from now, ``7d`` usually
    has 8 entries. For ``all``, the days run from the offer's start day to today, or to its end day if it has ended."""

    demographics: Optional[Demographics] = UNSET
    """Views and clicks in the period by age group and gender, the split the Ad Portal shows. **To protect members, a
    group with fewer than 5 views (or clicks) is hidden**, exactly as in the Ad Portal and its exports."""


class OfferAnalyticsDict(TypedDict):
    offer_id: NotRequired[int]
    interval: NotRequired[IntervalOrStr]
    start_datetime: NotRequired[str | None]
    end_datetime: NotRequired[str | None]
    status: NotRequired[str]
    metrics: NotRequired[MetricsAgilisAdvertisingRestApiOffersDict]
    time_zone: NotRequired[str]
    by_day: NotRequired[list[ByDayDict]]
    demographics: NotRequired[DemographicsDict]
