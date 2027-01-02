"""Generated from Smithy shape ``com.amazonaws.billingconductor#CurrencyCode``."""

from typing import Literal, TypeAlias, cast

CurrencyCode: TypeAlias = Literal[
    "USD",
    "CNY",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CurrencyCode:
    return cast(CurrencyCode, data)
