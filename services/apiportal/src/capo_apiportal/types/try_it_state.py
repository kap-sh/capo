"""Generated from Smithy shape ``com.amazonaws.apiportal#TryItState``."""

from typing import Literal, TypeAlias, cast

TryItState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TryItState) -> str:
    return value


def _deserialize_json(data: str) -> TryItState:
    return cast(TryItState, data)
