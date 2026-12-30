"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfIpPool``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.ip_pool

__listOfIpPool: TypeAlias = list["capo_medialive.types.ip_pool.IpPool"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> __listOfIpPool:
    import capo_medialive.types.ip_pool

    out: __listOfIpPool = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.ip_pool.deserialize_json(item))
    return out
