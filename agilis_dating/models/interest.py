from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Interest(SdkBaseModel):
    """An interest that an Offer can target."""

    interest_id: Optional[int] = UNSET
    """Unique ID of the interest. Example: ``3``"""

    interest_name: Optional[str] = UNSET
    """Name of the interest. Example: ``"Cooking"``"""


class InterestDict(TypedDict):
    interest_id: NotRequired[int]
    interest_name: NotRequired[str]
