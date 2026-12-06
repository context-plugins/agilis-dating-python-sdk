from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpiresIn(str, Enum):
    """How long the old secret keeps signing. Default ``24h``. ``now`` stops it at once, for a secret that may have
    leaked."""

    NOW = "now"
    _1H = "1h"
    _24H = "24h"
    _7D = "7d"

    __str__ = str.__str__


ExpiresInOrStr: TypeAlias = Annotated[ExpiresIn | str, open_enum_validator(ExpiresIn)]
