"""Generated from Smithy shape ``com.amazonaws.outposts#MacAddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.mac_address

MacAddressList: TypeAlias = list["capo_outposts.types.mac_address.MacAddress"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MacAddressList:
    return [item for item in data if item is not None]
