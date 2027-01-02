"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#LogType``."""

from typing import Literal, TypeAlias, cast

LogType: TypeAlias = Literal[
    "AUDIO",
    "TEXT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LogType) -> str:
    return value


def _deserialize_json(data: str) -> LogType:
    return cast(LogType, data)
