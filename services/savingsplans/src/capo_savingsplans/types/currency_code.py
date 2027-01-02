"""Generated from Smithy shape ``com.amazonaws.savingsplans#CurrencyCode``."""

from typing import Literal, TypeAlias, cast

CurrencyCode: TypeAlias = Literal[
    "CNY",
    "USD",
    "EUR",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CurrencyCode) -> str:
    return value


def _deserialize_json(data: str) -> CurrencyCode:
    return cast(CurrencyCode, data)
