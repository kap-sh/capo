"""Generated from Smithy shape ``com.amazonaws.inspector2#IpV4AddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.ip_v4_address

IpV4AddressList: TypeAlias = list["capo_inspector2.types.ip_v4_address.IpV4Address"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IpV4AddressList:
    return [item for item in data if item is not None]
