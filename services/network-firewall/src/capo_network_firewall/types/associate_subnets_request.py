"""Generated from Smithy shape ``com.amazonaws.networkfirewall#AssociateSubnetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.nat_gateway_create_mappings_list
    import capo_network_firewall.types.resource_arn
    import capo_network_firewall.types.resource_name
    import capo_network_firewall.types.subnet_mappings
    import capo_network_firewall.types.update_token


class AssociateSubnetsRequest(TypedDict, closed=True):
    update_token: NotRequired["capo_network_firewall.types.update_token.UpdateToken"]
    """<p>An optional token that you can use for optimistic locking. Network Firewall returns a token to your requests that access the firewall. The token marks the state of the firewall resource at the time of the request. </p> <p>To make an unconditional change to the firewall, omit the token in your update request. Without the token, Network Firewall performs your updates regardless of whether the firewall has changed since you last retrieved it.</p> <p>To make a conditional change to the firewall, provide the token in your update request. Network Firewall uses the token to ensure that the firewall hasn't changed since you last retrieved it. If it has changed, the operation fails with an <code>InvalidTokenException</code>. If this happens, retrieve the firewall again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. </p>"""
    firewall_arn: NotRequired["capo_network_firewall.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the firewall.</p> <p>You must specify the ARN or the name, and you can specify both. </p>"""
    firewall_name: NotRequired["capo_network_firewall.types.resource_name.ResourceName"]
    """<p>The descriptive name of the firewall. You can't change the name of a firewall after you create it.</p> <p>You must specify the ARN or the name, and you can specify both. </p>"""
    subnet_mappings: "capo_network_firewall.types.subnet_mappings.SubnetMappings"
    """<p>The IDs of the subnets that you want to associate with the firewall. </p>"""
    nat_gateway_create_mappings: NotRequired[
        "capo_network_firewall.types.nat_gateway_create_mappings_list.NatGatewayCreateMappingsList"
    ]
    """<p>The NAT gateways that Network Firewall creates for the Availability Zones that you add to a proxy mode firewall. For a proxy mode firewall, you must specify one mapping for each Availability Zone in <code>SubnetMappings</code>, and no other Availability Zones. Each NAT gateway subnet must be in the firewall's VPC and can't be one of the firewall endpoint subnets.</p> <p>You can't specify this for a firewall that isn't a proxy mode firewall.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AssociateSubnetsRequest) -> dict:
    out: dict = {}
    if "update_token" in value:
        out["UpdateToken"] = value["update_token"]
    if "firewall_arn" in value:
        out["FirewallArn"] = value["firewall_arn"]
    if "firewall_name" in value:
        out["FirewallName"] = value["firewall_name"]
    import capo_network_firewall.types.subnet_mappings

    out["SubnetMappings"] = (
        capo_network_firewall.types.subnet_mappings._serialize_aws_json_1_0(
            value["subnet_mappings"]
        )
    )
    if "nat_gateway_create_mappings" in value:
        import capo_network_firewall.types.nat_gateway_create_mappings_list

        out["NatGatewayCreateMappings"] = (
            capo_network_firewall.types.nat_gateway_create_mappings_list._serialize_aws_json_1_0(
                value["nat_gateway_create_mappings"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateSubnetsRequest) -> dict:
    out: dict = {}
    if "update_token" in value:
        out["UpdateToken"] = value["update_token"]
    if "firewall_arn" in value:
        out["FirewallArn"] = value["firewall_arn"]
    if "firewall_name" in value:
        out["FirewallName"] = value["firewall_name"]
    import capo_network_firewall.types.subnet_mappings

    out["SubnetMappings"] = capo_network_firewall.types.subnet_mappings._serialize_cbor(
        value["subnet_mappings"]
    )
    if "nat_gateway_create_mappings" in value:
        import capo_network_firewall.types.nat_gateway_create_mappings_list

        out["NatGatewayCreateMappings"] = (
            capo_network_firewall.types.nat_gateway_create_mappings_list._serialize_cbor(
                value["nat_gateway_create_mappings"]
            )
        )
    return out
