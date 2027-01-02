"""Generated from Smithy shape ``com.amazonaws.connect#AfterContactWorkMode``."""

from typing import Literal, TypeAlias, cast

AfterContactWorkMode: TypeAlias = Literal[
    "ON",
    "OFF",
    "ON_DEMAND",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AfterContactWorkMode) -> str:
    return value


def _deserialize_json(data: str) -> AfterContactWorkMode:
    return cast(AfterContactWorkMode, data)
