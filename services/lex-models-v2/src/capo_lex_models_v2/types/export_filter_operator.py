"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ExportFilterOperator``."""

from typing import Literal, TypeAlias

ExportFilterOperator: TypeAlias = Literal[
    "CO",
    "EQ",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExportFilterOperator) -> str:
    return value
