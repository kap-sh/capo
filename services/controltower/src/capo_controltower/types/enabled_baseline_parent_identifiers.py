"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledBaselineParentIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.arn

EnabledBaselineParentIdentifiers: TypeAlias = list["capo_controltower.types.arn.Arn"]


# --- restJson1 ser/de ---
def _serialize_json(value: EnabledBaselineParentIdentifiers) -> list:
    return list(value)
