"""Generated from Smithy shape ``com.amazonaws.datazone#GovernedEntityType``."""

from typing import Literal, TypeAlias

GovernedEntityType: TypeAlias = Literal["ASSET",]


# --- restJson1 ser/de ---
def _serialize_json(value: GovernedEntityType) -> str:
    return value
