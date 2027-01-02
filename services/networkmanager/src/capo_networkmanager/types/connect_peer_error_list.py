"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_error

ConnectPeerErrorList: TypeAlias = list[
    "capo_networkmanager.types.connect_peer_error.ConnectPeerError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectPeerErrorList:
    import capo_networkmanager.types.connect_peer_error

    out: ConnectPeerErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.connect_peer_error._deserialize_json(item))
    return out
