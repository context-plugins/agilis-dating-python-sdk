from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

AddTestFundsErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _AddTestFundsError:
    def map(self, status_code: int, content: bytes) -> AddTestFundsErrorBody:
        match status_code:
            case 401 | 403 | 429:
                return decode_json[ReturnCode](content)
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_test_funds_error_mapper: Final[ErrorMapper[AddTestFundsErrorBody]] = _AddTestFundsError()
