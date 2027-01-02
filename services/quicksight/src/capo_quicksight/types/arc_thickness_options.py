"""Generated from Smithy shape ``com.amazonaws.quicksight#ArcThicknessOptions``."""

from typing import Literal, TypeAlias, cast

ArcThicknessOptions: TypeAlias = Literal[
    "SMALL",
    "MEDIUM",
    "LARGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ArcThicknessOptions) -> str:
    return value


def _deserialize_json(data: str) -> ArcThicknessOptions:
    return cast(ArcThicknessOptions, data)
