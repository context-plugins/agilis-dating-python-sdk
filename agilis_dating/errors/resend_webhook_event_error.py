from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

ResendWebhookEventErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _ResendWebhookEventError:
    def map(self, status_code: int, content: bytes) -> ResendWebhookEventErrorBody:
        match status_code:
            case 401 | 403 | 404 | 409 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


resend_webhook_event_error_mapper: Final[ErrorMapper[ResendWebhookEventErrorBody]] = _ResendWebhookEventError()
