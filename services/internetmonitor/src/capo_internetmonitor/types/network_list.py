"""Generated from Smithy shape ``com.amazonaws.internetmonitor#NetworkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_internetmonitor.types.network

NetworkList: TypeAlias = list["capo_internetmonitor.types.network.Network"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkList:
    import capo_internetmonitor.types.network

    out: NetworkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_internetmonitor.types.network._deserialize_json(item))
    return out
