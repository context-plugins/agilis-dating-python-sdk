from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

UpdateWebhookEndpointErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _UpdateWebhookEndpointError:
    def map(self, status_code: int, content: bytes) -> UpdateWebhookEndpointErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429:
                return decode_json[ReturnCode](content)
            case _:
                return RawError(status_code, content)


update_webhook_endpoint_error_mapper: Final[ErrorMapper[UpdateWebhookEndpointErrorBody]] = _UpdateWebhookEndpointError()
