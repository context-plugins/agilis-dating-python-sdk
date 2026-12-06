from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PausedBy(str, Enum):
    """Who paused it: your organisation, or Agilis."""

    BUSINESS = "business"
    AGILIS = "agilis"

    __str__ = str.__str__


PausedByOrStr: TypeAlias = Annotated[PausedBy | str, open_enum_validator(PausedBy)]
