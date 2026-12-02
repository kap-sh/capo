"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageSpread``."""

from typing import Literal, TypeAlias, cast

"""How similar customers of one type are in how much they use the app."""
UsageSpread: TypeAlias = Literal[
    "SIMILAR",
    "NORMAL",
    "VARIED",
    "EXTREME",
]


# --- restJson1 ser/de ---
def serialize_json(value: UsageSpread) -> str:
    return value


def deserialize_json(data: str) -> UsageSpread:
    return cast(UsageSpread, data)
