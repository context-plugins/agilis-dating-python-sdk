from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

GetEventConfigErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _GetEventConfigError:
    def map(self, status_code: int, content: bytes) -> GetEventConfigErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


get_event_config_error_mapper: Final[ErrorMapper[GetEventConfigErrorBody]] = _GetEventConfigError()
