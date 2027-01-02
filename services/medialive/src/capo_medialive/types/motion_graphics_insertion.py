"""Generated from Smithy shape ``com.amazonaws.medialive#MotionGraphicsInsertion``."""

from typing import Literal, TypeAlias, cast

"""Motion Graphics Insertion"""
MotionGraphicsInsertion: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MotionGraphicsInsertion) -> str:
    return value


def _deserialize_json(data: str) -> MotionGraphicsInsertion:
    return cast(MotionGraphicsInsertion, data)
