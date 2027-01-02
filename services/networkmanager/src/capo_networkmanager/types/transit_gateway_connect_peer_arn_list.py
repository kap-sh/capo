"""Generated from Smithy shape ``com.amazonaws.networkmanager#TransitGatewayConnectPeerArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.transit_gateway_connect_peer_arn

TransitGatewayConnectPeerArnList: TypeAlias = list[
    "capo_networkmanager.types.transit_gateway_connect_peer_arn.TransitGatewayConnectPeerArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TransitGatewayConnectPeerArnList) -> list:
    return list(value)
