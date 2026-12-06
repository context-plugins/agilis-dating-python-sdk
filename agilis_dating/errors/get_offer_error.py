from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

GetOfferErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _GetOfferError:
    def map(self, status_code: int, content: bytes) -> GetOfferErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[ReturnCode](content)
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_offer_error_mapper: Final[ErrorMapper[GetOfferErrorBody]] = _GetOfferError()
