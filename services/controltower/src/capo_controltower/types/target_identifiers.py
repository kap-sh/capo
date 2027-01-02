"""Generated from Smithy shape ``com.amazonaws.controltower#TargetIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.target_identifier

TargetIdentifiers: TypeAlias = list[
    "capo_controltower.types.target_identifier.TargetIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetIdentifiers) -> list:
    return list(value)
