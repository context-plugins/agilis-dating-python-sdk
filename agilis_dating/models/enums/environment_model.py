from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnvironmentModel(str, Enum):
    """``TEST`` or ``LIVE``. Must be your API key's own mode (HTTP 403 otherwise). Decides whether ``balance_after``
    subtracts the fee; ``balance`` is the balance for that mode."""

    TEST = "TEST"
    LIVE = "LIVE"

    __str__ = str.__str__


EnvironmentModelOrStr: TypeAlias = Annotated[EnvironmentModel | str, open_enum_validator(EnvironmentModel)]
