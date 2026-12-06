from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Crop(SdkBaseModel):
    x: Optional[int] = UNSET
    y: Optional[int] = UNSET
    w: Optional[int] = UNSET
    h: Optional[int] = UNSET


class CropDict(TypedDict):
    x: NotRequired[int]
    y: NotRequired[int]
    w: NotRequired[int]
    h: NotRequired[int]
