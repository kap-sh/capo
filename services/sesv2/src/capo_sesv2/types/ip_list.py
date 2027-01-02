"""Generated from Smithy shape ``com.amazonaws.sesv2#IpList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.ip

IpList: TypeAlias = list["capo_sesv2.types.ip.Ip"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IpList:
    return [item for item in data if item is not None]
