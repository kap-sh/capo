"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateTransitGatewayPeeringRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.client_token
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.tag_list
    import capo_networkmanager.types.transit_gateway_arn


class CreateTransitGatewayPeeringRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of a core network.</p>"""
    transit_gateway_arn: (
        "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn"
    )
    """<p>The ARN of the transit gateway for the peering request.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The list of key-value tags associated with the request.</p>"""
    client_token: NotRequired["capo_networkmanager.types.client_token.ClientToken"]
    """<p>The client token associated with the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTransitGatewayPeeringRequest) -> dict:
    out: dict = {}
    out["CoreNetworkId"] = value["core_network_id"]
    out["TransitGatewayArn"] = value["transit_gateway_arn"]
    if "tags" in value:
        import capo_networkmanager.types.tag_list

        out["Tags"] = capo_networkmanager.types.tag_list._serialize_json(value["tags"])
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out
