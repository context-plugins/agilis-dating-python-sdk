from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GenderAll(str, Enum):
    MALE = "Male"
    FEMALE = "Female"
    NON_BINARY = "Non-binary"
    ALL = "All"

    __str__ = str.__str__


GenderAllOrStr: TypeAlias = Annotated[GenderAll | str, open_enum_validator(GenderAll)]
