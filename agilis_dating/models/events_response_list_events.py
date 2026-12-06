from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict
from .page import Page, PageDict


class EventsResponseListEvents(SdkBaseModel):
    data: Optional[list[Event]] = UNSET
    pagination: Optional[Page] = UNSET
    """Where a list response is in the whole list: the page size, how many items this page has, and the cursor for the
    next page."""


class EventsResponseListEventsDict(TypedDict):
    data: NotRequired[list[EventDict]]
    pagination: NotRequired[PageDict]
