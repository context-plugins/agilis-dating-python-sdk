from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datum import Datum, DatumDict


class WebhookEndpointsResponse(SdkBaseModel):
    return_code: Optional[str] = UNSET
    data: Optional[list[Datum]] = UNSET


class WebhookEndpointsResponseDict(TypedDict):
    return_code: NotRequired[str]
    data: NotRequired[list[DatumDict]]
