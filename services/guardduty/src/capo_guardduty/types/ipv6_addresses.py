"""Generated from Smithy shape ``com.amazonaws.guardduty#Ipv6Addresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

Ipv6Addresses: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Ipv6Addresses:
    return [item for item in data if item is not None]
