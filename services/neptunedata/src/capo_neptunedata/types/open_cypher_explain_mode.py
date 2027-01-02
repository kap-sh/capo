"""Generated from Smithy shape ``com.amazonaws.neptunedata#OpenCypherExplainMode``."""

from typing import Literal, TypeAlias

OpenCypherExplainMode: TypeAlias = Literal[
    "static",
    "dynamic",
    "details",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OpenCypherExplainMode) -> str:
    return value
