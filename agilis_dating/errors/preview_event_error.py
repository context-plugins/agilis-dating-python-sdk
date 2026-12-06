from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

PreviewEventErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _PreviewEventError:
    def map(self, status_code: int, content: bytes) -> PreviewEventErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


preview_event_error_mapper: Final[ErrorMapper[PreviewEventErrorBody]] = _PreviewEventError()
