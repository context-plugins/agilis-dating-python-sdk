from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metrics import Metrics, MetricsDict


class EventsAnalyticsResponse(SdkBaseModel):
    event_id: Optional[int] = UNSET
    interval: Optional[str] = UNSET
    starts_at: Optional[str] = UNSET
    ends_at: Optional[str] = UNSET
    status: Optional[str] = UNSET
    metrics: Optional[Metrics] = UNSET
    as_of: Optional[str] = UNSET


class EventsAnalyticsResponseDict(TypedDict):
    event_id: NotRequired[int]
    interval: NotRequired[str]
    starts_at: NotRequired[str]
    ends_at: NotRequired[str]
    status: NotRequired[str]
    metrics: NotRequired[MetricsDict]
    as_of: NotRequired[str]
