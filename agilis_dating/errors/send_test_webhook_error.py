from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

SendTestWebhookErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _SendTestWebhookError:
    def map(self, status_code: int, content: bytes) -> SendTestWebhookErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


send_test_webhook_error_mapper: Final[ErrorMapper[SendTestWebhookErrorBody]] = _SendTestWebhookError()
