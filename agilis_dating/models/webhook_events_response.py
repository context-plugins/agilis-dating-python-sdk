from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datum_webhook_events_response import DatumWebhookEventsResponse, DatumWebhookEventsResponseDict
from .page import Page, PageDict


class WebhookEventsResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    data: Optional[list[DatumWebhookEventsResponse]] = UNSET
    pagination: Optional[Page] = UNSET
    """Where a list response is in the whole list: the page size, how many items this page has, and the cursor for the
    next page."""


class WebhookEventsResponseDict(TypedDict):
    return_code: NotRequired[str]
    data: NotRequired[list[DatumWebhookEventsResponseDict]]
    pagination: NotRequired[PageDict]
