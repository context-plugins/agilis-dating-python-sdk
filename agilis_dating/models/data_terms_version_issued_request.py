from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DataTermsVersionIssuedRequest(SdkBaseModel):
    object_: str | None = Field(alias="object")
    version: Optional[str] = UNSET
    """The version label."""

    issued_at: Optional[RFC3339DateTime] = UNSET
    """When it was issued (UTC)."""

    url: Optional[str] = UNSET
    """Where to read them."""

    accept_url: Optional[str] = UNSET
    """Where an Org Admin accepts them."""

    acceptance_needed_to_create: Optional[bool] = UNSET
    """Always true: creating Offers and Events waits for acceptance."""


class DataTermsVersionIssuedRequestDict(TypedDict):
    object_: str | None
    version: NotRequired[str]
    issued_at: NotRequired[RFC3339DateTime]
    url: NotRequired[str]
    accept_url: NotRequired[str]
    acceptance_needed_to_create: NotRequired[bool]
