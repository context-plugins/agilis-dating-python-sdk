from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .interest import Interest, InterestDict


class InterestsResponse(SdkBaseModel):
    interests: Optional[list[Interest]] = UNSET


class InterestsResponseDict(TypedDict):
    interests: NotRequired[list[InterestDict]]
