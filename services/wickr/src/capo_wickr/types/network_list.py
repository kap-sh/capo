"""Generated from Smithy shape ``com.amazonaws.wickr#NetworkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.network

NetworkList: TypeAlias = list["capo_wickr.types.network.Network"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkList:
    import capo_wickr.types.network

    out: NetworkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.network._deserialize_json(item))
    return out
