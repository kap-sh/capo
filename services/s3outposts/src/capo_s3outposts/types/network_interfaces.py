"""Generated from Smithy shape ``com.amazonaws.s3outposts#NetworkInterfaces``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3outposts.types.network_interface

NetworkInterfaces: TypeAlias = list[
    "capo_s3outposts.types.network_interface.NetworkInterface"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkInterfaces:
    import capo_s3outposts.types.network_interface

    out: NetworkInterfaces = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3outposts.types.network_interface._deserialize_json(item))
    return out
