from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

DeleteOfferErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _DeleteOfferError:
    def map(self, status_code: int, content: bytes) -> DeleteOfferErrorBody:
        match status_code:
            case 401 | 409 | 429:
                return decode_json[ReturnCode](content)
            case 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_offer_error_mapper: Final[ErrorMapper[DeleteOfferErrorBody]] = _DeleteOfferError()
