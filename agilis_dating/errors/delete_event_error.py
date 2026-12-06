from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

DeleteEventErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _DeleteEventError:
    def map(self, status_code: int, content: bytes) -> DeleteEventErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


delete_event_error_mapper: Final[ErrorMapper[DeleteEventErrorBody]] = _DeleteEventError()
