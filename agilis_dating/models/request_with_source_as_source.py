from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.source import SourceOrStr


class RequestWithSourceAsSource(SdkBaseModel):
    source: Optional[SourceOrStr] = UNSET
    """What caused the change: your API key, the MCP server, the Ad Portal, Agilis, or the system (a scheduled start or
    end)."""

    idempotency_key: OptionalNullable[str] = UNSET
    """The Idempotency-Key of the request that caused it, if any."""


class RequestWithSourceAsSourceDict(TypedDict):
    source: NotRequired[SourceOrStr]
    idempotency_key: NotRequired[str | None]
