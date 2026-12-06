from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventsRescheduleResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    message: Optional[str] = UNSET
    event_id: Optional[int] = UNSET
    status: Optional[str] = UNSET
    starts_at: Optional[str] = UNSET
    ends_at: Optional[str] = UNSET


class EventsRescheduleResponseDict(TypedDict):
    return_code: NotRequired[str]
    message: NotRequired[str]
    event_id: NotRequired[int]
    status: NotRequired[str]
    starts_at: NotRequired[str]
    ends_at: NotRequired[str]
