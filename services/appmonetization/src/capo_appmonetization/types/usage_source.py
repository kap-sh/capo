"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageSource``."""

from typing import Literal, TypeAlias, cast

"""Where an action's typical usage came from."""
UsageSource: TypeAlias = Literal[
    "ESTIMATE",
    "MEASURED",
]


# --- restJson1 ser/de ---
def serialize_json(value: UsageSource) -> str:
    return value


def deserialize_json(data: str) -> UsageSource:
    return cast(UsageSource, data)
