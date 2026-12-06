from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.return_code import ReturnCode

CreateOfferErrorBody: TypeAlias = ReturnCode | RawError


@dataclass(frozen=True, slots=True)
class _CreateOfferError:
    def map(self, status_code: int, content: bytes) -> CreateOfferErrorBody:
        match status_code:
            case 400 | 401 | 403 | 409 | 422 | 429:
                return decode_json[ReturnCode](content)
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_offer_error_mapper: Final[ErrorMapper[CreateOfferErrorBody]] = _CreateOfferError()
