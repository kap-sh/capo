"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ConstraintValueSources``."""

from typing import TypeAlias

ConstraintValueSources: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConstraintValueSources:
    return [item for item in data if item is not None]
