from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.environment_agilis_advertising_rest_api_offers import EnvironmentAgilisAdvertisingRestApiOffersOrStr
from .enums.gender_all import GenderAllOrStr


class OffersPriceEstimateRequest(SdkBaseModel):
    start_datetime: RFC3339DateTime
    """ISO 8601, UTC. Now or later: a start more than 60 seconds before now (UTC) is refused with ``E1``. Example:
    ``"2027-07-10T08:00:00Z"``"""

    end_datetime: RFC3339DateTime
    """ISO 8601, UTC. Example: ``"2027-07-12T20:30:00Z"``"""

    location: list[float]
    """Latitude and longitude. Example: ``[51.5074, -0.1278]``"""

    radius: int
    """Miles, minimum 5, maximum 30. Example: ``10``"""

    gender: Optional[list[GenderAllOrStr]] = UNSET
    """One or more of ``Male``, ``Female``, ``Non-binary``, ``All``. Omit, or include ``All``, to reach every gender.
    Example: ``["Male", "Female"]``"""

    interests: Optional[list[int]] = UNSET
    """Interest ids from ``GET /interests``. A user matches if they share any of them. Omit to apply no interest filter.
    Example: ``[3, 7]``"""

    environment: Optional[EnvironmentAgilisAdvertisingRestApiOffersOrStr] = UNSET
    """``TEST`` or ``LIVE``. Defaults to your API key's own mode. If sent, it must be your key's mode (HTTP 403
    otherwise). The Ad Unit price is the same in both."""


class OffersPriceEstimateRequestDict(TypedDict):
    start_datetime: RFC3339DateTime
    end_datetime: RFC3339DateTime
    location: list[float]
    radius: int
    gender: NotRequired[list[GenderAllOrStr]]
    interests: NotRequired[list[int]]
    environment: NotRequired[EnvironmentAgilisAdvertisingRestApiOffersOrStr]
