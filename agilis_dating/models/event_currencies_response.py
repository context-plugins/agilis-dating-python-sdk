from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventCurrenciesResponse(SdkBaseModel):
    currencies: Optional[list[str]] = UNSET


class EventCurrenciesResponseDict(TypedDict):
    currencies: NotRequired[list[str]]
