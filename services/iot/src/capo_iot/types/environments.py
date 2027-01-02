"""Generated from Smithy shape ``com.amazonaws.iot#Environments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.environment

Environments: TypeAlias = list["capo_iot.types.environment.Environment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Environments:
    return [item for item in data if item is not None]
