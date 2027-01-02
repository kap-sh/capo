"""Generated from Smithy shape ``com.amazonaws.ram#PolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.policy

PolicyList: TypeAlias = list["capo_ram.types.policy.Policy"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyList:
    return [item for item in data if item is not None]
