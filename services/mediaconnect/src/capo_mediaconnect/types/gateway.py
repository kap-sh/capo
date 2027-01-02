"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Gateway``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_gateway_network
    import capo_mediaconnect.types.__list_of_message_detail
    import capo_mediaconnect.types.__list_of_string
    import capo_mediaconnect.types.gateway_state


class Gateway(TypedDict, closed=True):
    egress_cidr_blocks: NotRequired[
        "capo_mediaconnect.types.__list_of_string.__listOfString"
    ]
    """<p> The range of IP addresses that contribute content or initiate output requests for flows communicating with this gateway. These IP addresses should be in the form of a Classless Inter-Domain Routing (CIDR) block; for example, 10.0.0.0/16.</p>"""
    gateway_arn: NotRequired["str"]
    """<p> The Amazon Resource Name (ARN) of the gateway.</p>"""
    gateway_messages: NotRequired[
        "capo_mediaconnect.types.__list_of_message_detail.__listOfMessageDetail"
    ]
    """<p>Messages with information about the gateway. </p>"""
    gateway_state: NotRequired["capo_mediaconnect.types.gateway_state.GatewayState"]
    """<p> The current status of the gateway.</p>"""
    name: NotRequired["str"]
    """<p> The name of the gateway. This name can not be modified after the gateway is created.</p>"""
    networks: NotRequired[
        "capo_mediaconnect.types.__list_of_gateway_network.__listOfGatewayNetwork"
    ]
    """<p> The list of networks in the gateway.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Gateway:
    out: Gateway = {}  # type: ignore[typeddict-item]
    if data.get("egressCidrBlocks") is not None:
        import capo_mediaconnect.types.__list_of_string

        out["egress_cidr_blocks"] = (
            capo_mediaconnect.types.__list_of_string._deserialize_json(
                data["egressCidrBlocks"]
            )
        )
    if data.get("gatewayArn") is not None:
        out["gateway_arn"] = data["gatewayArn"]
    if data.get("gatewayMessages") is not None:
        import capo_mediaconnect.types.__list_of_message_detail

        out["gateway_messages"] = (
            capo_mediaconnect.types.__list_of_message_detail._deserialize_json(
                data["gatewayMessages"]
            )
        )
    if data.get("gatewayState") is not None:
        import capo_mediaconnect.types.gateway_state

        out["gateway_state"] = capo_mediaconnect.types.gateway_state._deserialize_json(
            data["gatewayState"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("networks") is not None:
        import capo_mediaconnect.types.__list_of_gateway_network

        out["networks"] = (
            capo_mediaconnect.types.__list_of_gateway_network._deserialize_json(
                data["networks"]
            )
        )
    return out
