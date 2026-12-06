from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

PublishEventErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _PublishEventError:
    def map(self, status_code: int, content: bytes) -> PublishEventErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 422 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


publish_event_error_mapper: Final[ErrorMapper[PublishEventErrorBody]] = _PublishEventError()
