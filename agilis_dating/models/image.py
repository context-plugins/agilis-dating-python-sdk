from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crop import Crop, CropDict


class Image(SdkBaseModel):
    preview_url: Optional[str] = UNSET
    width: Optional[int] = UNSET
    height: Optional[int] = UNSET
    master_width: Optional[int] = UNSET
    master_height: Optional[int] = UNSET
    crop: Optional[Crop] = UNSET
    preview_token: Optional[str] = UNSET
    expires_at: Optional[str] = UNSET


class ImageDict(TypedDict):
    preview_url: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    master_width: NotRequired[int]
    master_height: NotRequired[int]
    crop: NotRequired[CropDict]
    preview_token: NotRequired[str]
    expires_at: NotRequired[str]
