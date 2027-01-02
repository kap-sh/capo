"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordFilterName``."""

from typing import Literal, TypeAlias

RegistryRecordFilterName: TypeAlias = Literal[
    "name",
    "status",
    "recordType",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordFilterName) -> str:
    return value
