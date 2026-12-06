from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResumedBy(str, Enum):
    """Who resumed it: your organisation, or Agilis."""

    BUSINESS = "business"
    AGILIS = "agilis"

    __str__ = str.__str__


ResumedByOrStr: TypeAlias = Annotated[ResumedBy | str, open_enum_validator(ResumedBy)]
