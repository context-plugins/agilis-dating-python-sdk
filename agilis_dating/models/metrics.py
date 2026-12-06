from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Metrics(SdkBaseModel):
    clicks: Optional[int] = UNSET
    attendees: Optional[str] = UNSET
    invites_sent: Optional[str] = UNSET
    invites_accepted: Optional[str] = UNSET


class MetricsDict(TypedDict):
    clicks: NotRequired[int]
    attendees: NotRequired[str]
    invites_sent: NotRequired[str]
    invites_accepted: NotRequired[str]
