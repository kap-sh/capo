"""Generated from Smithy shape ``com.amazonaws.quicksight#PivotTableSubtotalLevel``."""

from typing import Literal, TypeAlias, cast

PivotTableSubtotalLevel: TypeAlias = Literal[
    "ALL",
    "CUSTOM",
    "LAST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PivotTableSubtotalLevel) -> str:
    return value


def _deserialize_json(data: str) -> PivotTableSubtotalLevel:
    return cast(PivotTableSubtotalLevel, data)
