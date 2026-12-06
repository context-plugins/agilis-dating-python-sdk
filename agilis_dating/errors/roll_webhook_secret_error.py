from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

RollWebhookSecretErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _RollWebhookSecretError:
    def map(self, status_code: int, content: bytes) -> RollWebhookSecretErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


roll_webhook_secret_error_mapper: Final[ErrorMapper[RollWebhookSecretErrorBody]] = _RollWebhookSecretError()
