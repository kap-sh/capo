"""Generated from Smithy shape ``com.amazonaws.appmonetization#MaxTierStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether a Max plan is included, and why."""
MaxTierStatus: TypeAlias = Literal[
    "INCLUDED",
    "INCLUDED_AS_REQUESTED",
    "NOT_INCLUDED",
]


# --- restJson1 ser/de ---
def serialize_json(value: MaxTierStatus) -> str:
    return value


def deserialize_json(data: str) -> MaxTierStatus:
    return cast(MaxTierStatus, data)
