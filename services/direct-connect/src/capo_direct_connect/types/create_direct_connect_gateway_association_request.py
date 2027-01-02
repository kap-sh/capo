"""Generated from Smithy shape ``com.amazonaws.directconnect#CreateDirectConnectGatewayAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway_id
    import capo_direct_connect.types.gateway_id_to_associate
    import capo_direct_connect.types.route_filter_prefix_list
    import capo_direct_connect.types.virtual_gateway_id


class CreateDirectConnectGatewayAssociationRequest(TypedDict, closed=True):
    direct_connect_gateway_id: (
        "capo_direct_connect.types.direct_connect_gateway_id.DirectConnectGatewayId"
    )
    """<p>The ID of the Direct Connect gateway.</p>"""
    gateway_id: NotRequired[
        "capo_direct_connect.types.gateway_id_to_associate.GatewayIdToAssociate"
    ]
    """<p>The ID of the virtual private gateway or transit gateway.</p>"""
    add_allowed_prefixes_to_direct_connect_gateway: NotRequired[
        "capo_direct_connect.types.route_filter_prefix_list.RouteFilterPrefixList"
    ]
    """<p>The Amazon VPC prefixes to advertise to the Direct Connect gateway</p> <p>This parameter is required when you create an association to a transit gateway.</p> <p>For information about how to set the prefixes, see <a href="https://docs.aws.amazon.com/directconnect/latest/UserGuide/multi-account-associate-vgw.html#allowed-prefixes">Allowed Prefixes</a> in the <i>Direct Connect User Guide</i>.</p>"""
    virtual_gateway_id: NotRequired[
        "capo_direct_connect.types.virtual_gateway_id.VirtualGatewayId"
    ]
    """<p>The ID of the virtual private gateway.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: CreateDirectConnectGatewayAssociationRequest,
) -> dict:
    out: dict = {}
    out["directConnectGatewayId"] = value["direct_connect_gateway_id"]
    if "gateway_id" in value:
        out["gatewayId"] = value["gateway_id"]
    if "add_allowed_prefixes_to_direct_connect_gateway" in value:
        import capo_direct_connect.types.route_filter_prefix_list

        out["addAllowedPrefixesToDirectConnectGateway"] = (
            capo_direct_connect.types.route_filter_prefix_list._serialize_aws_json_1_1(
                value["add_allowed_prefixes_to_direct_connect_gateway"]
            )
        )
    if "virtual_gateway_id" in value:
        out["virtualGatewayId"] = value["virtual_gateway_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateDirectConnectGatewayAssociationRequest) -> dict:
    out: dict = {}
    out["directConnectGatewayId"] = value["direct_connect_gateway_id"]
    if "gateway_id" in value:
        out["gatewayId"] = value["gateway_id"]
    if "add_allowed_prefixes_to_direct_connect_gateway" in value:
        import capo_direct_connect.types.route_filter_prefix_list

        out["addAllowedPrefixesToDirectConnectGateway"] = (
            capo_direct_connect.types.route_filter_prefix_list._serialize_cbor(
                value["add_allowed_prefixes_to_direct_connect_gateway"]
            )
        )
    if "virtual_gateway_id" in value:
        out["virtualGatewayId"] = value["virtual_gateway_id"]
    return out
