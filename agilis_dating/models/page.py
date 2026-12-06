from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Page(SdkBaseModel):
    """Where a list response is in the whole list: the page size, how many items this page has, and the cursor for the
    next page."""

    limit: Optional[int] = UNSET
    """The page size asked for (default 20, at most 100)."""

    count: Optional[int] = UNSET
    """How many items this page has."""

    has_more: Optional[bool] = UNSET
    """Whether there is another page."""

    next_cursor: OptionalNullable[str] = UNSET
    """Pass as ``cursor`` to get the next page; null on the last page."""


class PageDict(TypedDict):
    limit: NotRequired[int]
    count: NotRequired[int]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
