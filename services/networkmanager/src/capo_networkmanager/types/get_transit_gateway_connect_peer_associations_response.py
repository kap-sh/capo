"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetTransitGatewayConnectPeerAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.transit_gateway_connect_peer_association_list


class GetTransitGatewayConnectPeerAssociationsResponse(TypedDict, closed=True):
    transit_gateway_connect_peer_associations: NotRequired[
        "capo_networkmanager.types.transit_gateway_connect_peer_association_list.TransitGatewayConnectPeerAssociationList"
    ]
    """<p>Information about the transit gateway Connect peer associations.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token to use for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTransitGatewayConnectPeerAssociationsResponse:
    out: GetTransitGatewayConnectPeerAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransitGatewayConnectPeerAssociations") is not None:
        import capo_networkmanager.types.transit_gateway_connect_peer_association_list

        out["transit_gateway_connect_peer_associations"] = (
            capo_networkmanager.types.transit_gateway_connect_peer_association_list._deserialize_json(
                data["TransitGatewayConnectPeerAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
