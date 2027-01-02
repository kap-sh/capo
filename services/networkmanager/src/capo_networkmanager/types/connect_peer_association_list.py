"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_association

ConnectPeerAssociationList: TypeAlias = list[
    "capo_networkmanager.types.connect_peer_association.ConnectPeerAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectPeerAssociationList:
    import capo_networkmanager.types.connect_peer_association

    out: ConnectPeerAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.connect_peer_association._deserialize_json(item)
        )
    return out
