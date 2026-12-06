from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.gender import GenderOrStr


class ByGender(SdkBaseModel):
    gender: Optional[GenderOrStr] = UNSET
    count: Optional[int] = UNSET


class ByGenderDict(TypedDict):
    gender: NotRequired[GenderOrStr]
    count: NotRequired[int]
