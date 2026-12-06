from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

CreateWebhookEndpointErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _CreateWebhookEndpointError:
    def map(self, status_code: int, content: bytes) -> CreateWebhookEndpointErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


create_webhook_endpoint_error_mapper: Final[ErrorMapper[CreateWebhookEndpointErrorBody]] = _CreateWebhookEndpointError()
