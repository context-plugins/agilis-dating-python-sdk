from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

GetEventAnalyticsErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _GetEventAnalyticsError:
    def map(self, status_code: int, content: bytes) -> GetEventAnalyticsErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429:
                return decode_json[ReturnCode](content)
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_event_analytics_error_mapper: Final[ErrorMapper[GetEventAnalyticsErrorBody]] = _GetEventAnalyticsError()
