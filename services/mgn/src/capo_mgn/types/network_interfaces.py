"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkInterfaces``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_interface

NetworkInterfaces: TypeAlias = list["capo_mgn.types.network_interface.NetworkInterface"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkInterfaces:
    import capo_mgn.types.network_interface

    out: NetworkInterfaces = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.network_interface._deserialize_json(item))
    return out
