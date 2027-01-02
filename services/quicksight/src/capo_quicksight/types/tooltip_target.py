"""Generated from Smithy shape ``com.amazonaws.quicksight#TooltipTarget``."""

from typing import Literal, TypeAlias, cast

TooltipTarget: TypeAlias = Literal[
    "BOTH",
    "BAR",
    "LINE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TooltipTarget) -> str:
    return value


def _deserialize_json(data: str) -> TooltipTarget:
    return cast(TooltipTarget, data)
