from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnvironmentPublishEvent(str, Enum):
    """``TEST`` or ``LIVE``. Must be your API key's own mode: a ``pk_live_`` key publishes LIVE events only, a
    ``pk_test_`` key TEST events only (HTTP 403 otherwise). A TEST event is validated, classified and moderated in full,
    including the balance check against your TEST balance, but is never charged, never invoiced and never shown to
    members."""

    TEST = "TEST"
    LIVE = "LIVE"

    __str__ = str.__str__


EnvironmentPublishEventOrStr: TypeAlias = Annotated[
    EnvironmentPublishEvent | str, open_enum_validator(EnvironmentPublishEvent)
]
