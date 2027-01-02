"""Generated from Smithy shape ``com.amazonaws.batch#JobDefinitionType``."""

from typing import Literal, TypeAlias

JobDefinitionType: TypeAlias = Literal[
    "container",
    "multinode",
]


# --- restJson1 ser/de ---
def _serialize_json(value: JobDefinitionType) -> str:
    return value
