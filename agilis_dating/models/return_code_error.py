from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ReturnCodeError(SdkBaseModel):
    """The body of an error response: a return code, scoped to the endpoint, and a message."""

    return_code: OptionalNullable[str] = UNSET
    """S1/S2 on success, E1–E16 on error. The meaning depends on the endpoint: see its x-return-codes."""

    message: Optional[str] = UNSET
    """What went wrong, in English."""


class ReturnCodeErrorDict(TypedDict):
    return_code: NotRequired[str | None]
    message: NotRequired[str]
