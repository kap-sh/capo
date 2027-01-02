"""Generated from Smithy shape ``com.amazonaws.outposts#CIDRList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.cidr

CIDRList: TypeAlias = list["capo_outposts.types.cidr.CIDR"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CIDRList:
    return [item for item in data if item is not None]
