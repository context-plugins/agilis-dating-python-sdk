from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

ListCategoriesErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _ListCategoriesError:
    def map(self, status_code: int, content: bytes) -> ListCategoriesErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ReturnCode](content)
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_categories_error_mapper: Final[ErrorMapper[ListCategoriesErrorBody]] = _ListCategoriesError()
