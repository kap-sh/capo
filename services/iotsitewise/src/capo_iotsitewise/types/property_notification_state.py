"""Generated from Smithy shape ``com.amazonaws.iotsitewise#PropertyNotificationState``."""

from typing import Literal, TypeAlias, cast

PropertyNotificationState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PropertyNotificationState) -> str:
    return value


def _deserialize_json(data: str) -> PropertyNotificationState:
    return cast(PropertyNotificationState, data)
