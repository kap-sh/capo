"""Generated from Smithy shape ``com.amazonaws.repostspace#TierLevel``."""

from typing import Literal, TypeAlias, cast

TierLevel: TypeAlias = Literal[
    "BASIC",
    "STANDARD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TierLevel) -> str:
    return value


def _deserialize_json(data: str) -> TierLevel:
    return cast(TierLevel, data)
