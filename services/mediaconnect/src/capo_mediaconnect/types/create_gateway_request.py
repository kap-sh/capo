"""Generated from Smithy shape ``com.amazonaws.mediaconnect#CreateGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_gateway_network
    import capo_mediaconnect.types.__list_of_string


class CreateGatewayRequest(TypedDict, closed=True):
    egress_cidr_blocks: NotRequired[
        "capo_mediaconnect.types.__list_of_string.__listOfString"
    ]
    """<p> The range of IP addresses that are allowed to contribute content or initiate output requests for flows communicating with this gateway. These IP addresses should be in the form of a Classless Inter-Domain Routing (CIDR) block; for example, 10.0.0.0/16.</p>"""
    name: NotRequired["str"]
    """<p> The name of the gateway. This name can not be modified after the gateway is created.</p>"""
    networks: NotRequired[
        "capo_mediaconnect.types.__list_of_gateway_network.__listOfGatewayNetwork"
    ]
    """<p> The list of networks that you want to add to the gateway.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateGatewayRequest) -> dict:
    out: dict = {}
    if "egress_cidr_blocks" in value:
        import capo_mediaconnect.types.__list_of_string

        out["egressCidrBlocks"] = (
            capo_mediaconnect.types.__list_of_string._serialize_json(
                value["egress_cidr_blocks"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "networks" in value:
        import capo_mediaconnect.types.__list_of_gateway_network

        out["networks"] = (
            capo_mediaconnect.types.__list_of_gateway_network._serialize_json(
                value["networks"]
            )
        )
    return out
