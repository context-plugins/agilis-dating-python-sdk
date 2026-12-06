from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnvironmentCreateOffer(str, Enum):
    """``TEST`` or ``LIVE``, in capitals. Must be your API key's own mode: a ``pk_live_`` key creates LIVE offers only,
    a ``pk_test_`` key TEST offers only."""

    TEST = "TEST"
    LIVE = "LIVE"

    __str__ = str.__str__


EnvironmentCreateOfferOrStr: TypeAlias = Annotated[
    EnvironmentCreateOffer | str, open_enum_validator(EnvironmentCreateOffer)
]
