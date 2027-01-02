"""Generated from Smithy shape ``com.amazonaws.networkmanager#EdgeSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string

EdgeSet: TypeAlias = list[
    "capo_networkmanager.types.constrained_string.ConstrainedString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EdgeSet:
    return [item for item in data if item is not None]
