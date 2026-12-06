from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class ByDay(SdkBaseModel):
    date: Optional[Date] = UNSET
    """The day, ``YYYY-MM-DD``, in ``time_zone``."""

    views: Optional[int] = UNSET
    """Views and clicks on that day."""

    clicks: Optional[int] = UNSET
    """Views and clicks on that day."""


class ByDayDict(TypedDict):
    date: NotRequired[Date]
    views: NotRequired[int]
    clicks: NotRequired[int]
