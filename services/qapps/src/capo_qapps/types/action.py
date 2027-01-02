"""Generated from Smithy shape ``com.amazonaws.qapps#Action``."""

from typing import Literal, TypeAlias, cast

Action: TypeAlias = Literal[
    "read",
    "write",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Action) -> str:
    return value


def _deserialize_json(data: str) -> Action:
    return cast(Action, data)
