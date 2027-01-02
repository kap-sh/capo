"""Generated from Smithy shape ``com.amazonaws.quicksight#NetworkInterfaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.network_interface

NetworkInterfaceList: TypeAlias = list[
    "capo_quicksight.types.network_interface.NetworkInterface"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkInterfaceList:
    import capo_quicksight.types.network_interface

    out: NetworkInterfaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.network_interface._deserialize_json(item))
    return out
