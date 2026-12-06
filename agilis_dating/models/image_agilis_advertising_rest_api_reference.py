from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageAgilisAdvertisingRestApiReference(SdkBaseModel):
    max_mb: Optional[int] = UNSET
    min_width: Optional[int] = UNSET
    min_height: Optional[int] = UNSET


class ImageAgilisAdvertisingRestApiReferenceDict(TypedDict):
    max_mb: NotRequired[int]
    min_width: NotRequired[int]
    min_height: NotRequired[int]
