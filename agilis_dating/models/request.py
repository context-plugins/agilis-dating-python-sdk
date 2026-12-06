from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Request(SdkBaseModel):
    source: Optional[str] = UNSET
    idempotency_key: Optional[Any] = UNSET
    """Can be null."""


class RequestDict(TypedDict):
    source: NotRequired[str]
    idempotency_key: NotRequired[Any]
