"""Generated from Smithy shape ``com.amazonaws.sesv2#DedicatedIpList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.dedicated_ip

DedicatedIpList: TypeAlias = list["capo_sesv2.types.dedicated_ip.DedicatedIp"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DedicatedIpList:
    import capo_sesv2.types.dedicated_ip

    out: DedicatedIpList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.dedicated_ip._deserialize_json(item))
    return out
