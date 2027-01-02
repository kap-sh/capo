"""Generated from Smithy shape ``com.amazonaws.inspector2#IpV6AddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.ip_v6_address

IpV6AddressList: TypeAlias = list["capo_inspector2.types.ip_v6_address.IpV6Address"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IpV6AddressList:
    return [item for item in data if item is not None]
