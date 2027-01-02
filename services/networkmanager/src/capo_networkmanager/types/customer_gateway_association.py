"""Generated from Smithy shape ``com.amazonaws.networkmanager#CustomerGatewayAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.customer_gateway_arn
    import capo_networkmanager.types.customer_gateway_association_state
    import capo_networkmanager.types.device_id
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.link_id


class CustomerGatewayAssociation(TypedDict, closed=True):
    customer_gateway_arn: NotRequired[
        "capo_networkmanager.types.customer_gateway_arn.CustomerGatewayArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the customer gateway.</p>"""
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network.</p>"""
    device_id: NotRequired["capo_networkmanager.types.device_id.DeviceId"]
    """<p>The ID of the device.</p>"""
    link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link.</p>"""
    state: NotRequired[
        "capo_networkmanager.types.customer_gateway_association_state.CustomerGatewayAssociationState"
    ]
    """<p>The association state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomerGatewayAssociation:
    out: CustomerGatewayAssociation = {}  # type: ignore[typeddict-item]
    if data.get("CustomerGatewayArn") is not None:
        out["customer_gateway_arn"] = data["CustomerGatewayArn"]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("LinkId") is not None:
        out["link_id"] = data["LinkId"]
    if data.get("State") is not None:
        import capo_networkmanager.types.customer_gateway_association_state

        out["state"] = (
            capo_networkmanager.types.customer_gateway_association_state._deserialize_json(
                data["State"]
            )
        )
    return out
