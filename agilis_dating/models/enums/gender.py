from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Gender(str, Enum):
    FEMALE = "Female"
    MALE = "Male"
    NON_BINARY = "Non-binary"

    __str__ = str.__str__


GenderOrStr: TypeAlias = Annotated[Gender | str, open_enum_validator(Gender)]
