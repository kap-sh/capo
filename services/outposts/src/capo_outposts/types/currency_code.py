"""Generated from Smithy shape ``com.amazonaws.outposts#CurrencyCode``."""

from typing import Literal, TypeAlias, cast

CurrencyCode: TypeAlias = Literal["USD",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CurrencyCode:
    return cast(CurrencyCode, data)
