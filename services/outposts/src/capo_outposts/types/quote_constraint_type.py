"""Generated from Smithy shape ``com.amazonaws.outposts#QuoteConstraintType``."""

from typing import Literal, TypeAlias, cast

QuoteConstraintType: TypeAlias = Literal[
    "RACK_MAXIMUM",
    "RACK_MAX_POWER_KVA",
    "RACK_MAX_WEIGHT_LBS",
    "RACK_SPACE_CONSTRAINED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: QuoteConstraintType) -> str:
    return value


def _deserialize_json(data: str) -> QuoteConstraintType:
    return cast(QuoteConstraintType, data)
