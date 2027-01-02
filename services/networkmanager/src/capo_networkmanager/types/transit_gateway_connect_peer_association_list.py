"""Generated from Smithy shape ``com.amazonaws.networkmanager#TransitGatewayConnectPeerAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.transit_gateway_connect_peer_association

TransitGatewayConnectPeerAssociationList: TypeAlias = list[
    "capo_networkmanager.types.transit_gateway_connect_peer_association.TransitGatewayConnectPeerAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TransitGatewayConnectPeerAssociationList:
    import capo_networkmanager.types.transit_gateway_connect_peer_association

    out: TransitGatewayConnectPeerAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.transit_gateway_connect_peer_association._deserialize_json(
                item
            )
        )
    return out
