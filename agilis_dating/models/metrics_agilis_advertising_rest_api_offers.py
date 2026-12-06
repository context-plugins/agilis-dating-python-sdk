from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricsAgilisAdvertisingRestApiOffers(SdkBaseModel):
    """Views and clicks in the period. A view is a time a member opened your offer; a click is a time a member selected
    its button, whatever its wording. A member who does either twice counts twice."""

    views: Optional[int] = UNSET
    clicks: Optional[int] = UNSET


class MetricsAgilisAdvertisingRestApiOffersDict(TypedDict):
    views: NotRequired[int]
    clicks: NotRequired[int]
