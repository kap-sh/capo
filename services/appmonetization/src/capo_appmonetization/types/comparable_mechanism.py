"""Generated from Smithy shape ``com.amazonaws.appmonetization#ComparableMechanism``."""

from typing import Literal, TypeAlias, cast

"""How a comparable app charges."""
ComparableMechanism: TypeAlias = Literal[
    "PAID_SUB",
    "PER_REQUEST",
    "FREE_CAPPED",
    "FREEMIUM",
    "ONE_TIME",
]


# --- restJson1 ser/de ---
def serialize_json(value: ComparableMechanism) -> str:
    return value


def deserialize_json(data: str) -> ComparableMechanism:
    return cast(ComparableMechanism, data)
