from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

EditEventErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _EditEventError:
    def map(self, status_code: int, content: bytes) -> EditEventErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


edit_event_error_mapper: Final[ErrorMapper[EditEventErrorBody]] = _EditEventError()
