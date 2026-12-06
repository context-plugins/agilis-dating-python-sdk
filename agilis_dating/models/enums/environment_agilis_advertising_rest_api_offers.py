from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnvironmentAgilisAdvertisingRestApiOffers(str, Enum):
    """``TEST`` or ``LIVE``. Defaults to your API key's own mode. If sent, it must be your key's mode (HTTP 403
    otherwise). The Ad Unit price is the same in both."""

    TEST = "TEST"
    LIVE = "LIVE"
    TEST2 = "test"
    LIVE2 = "live"

    __str__ = str.__str__


EnvironmentAgilisAdvertisingRestApiOffersOrStr: TypeAlias = Annotated[
    EnvironmentAgilisAdvertisingRestApiOffers | str, open_enum_validator(EnvironmentAgilisAdvertisingRestApiOffers)
]
