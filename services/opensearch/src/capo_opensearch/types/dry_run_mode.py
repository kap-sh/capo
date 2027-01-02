"""Generated from Smithy shape ``com.amazonaws.opensearch#DryRunMode``."""

from typing import Literal, TypeAlias

DryRunMode: TypeAlias = Literal[
    "Basic",
    "Verbose",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DryRunMode) -> str:
    return value
