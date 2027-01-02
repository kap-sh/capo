"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVpcEndpointServiceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.value_string_list
    import capo_ec2.types.vpc_endpoint_service_id


class ModifyVpcEndpointServiceConfigurationRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    service_id: NotRequired[
        "capo_ec2.types.vpc_endpoint_service_id.VpcEndpointServiceId"
    ]
    """<p>The ID of the service.</p>"""
    private_dns_name: NotRequired["capo_ec2.types.string.String"]
    """<p>(Interface endpoint configuration) The private DNS name to assign to the endpoint service.</p>"""
    remove_private_dns_name: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>(Interface endpoint configuration) Removes the private DNS name of the endpoint service.</p>"""
    acceptance_required: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether requests to create an endpoint to the service must be accepted.</p>"""
    add_network_load_balancer_arns: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The Amazon Resource Names (ARNs) of Network Load Balancers to add to the service configuration.</p>"""
    remove_network_load_balancer_arns: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The Amazon Resource Names (ARNs) of Network Load Balancers to remove from the service configuration.</p>"""
    add_gateway_load_balancer_arns: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The Amazon Resource Names (ARNs) of Gateway Load Balancers to add to the service configuration.</p>"""
    remove_gateway_load_balancer_arns: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The Amazon Resource Names (ARNs) of Gateway Load Balancers to remove from the service configuration.</p>"""
    add_supported_ip_address_types: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The IP address types to add to the service configuration.</p>"""
    remove_supported_ip_address_types: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The IP address types to remove from the service configuration.</p>"""
    add_supported_regions: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The supported Regions to add to the service configuration.</p>"""
    remove_supported_regions: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The supported Regions to remove from the service configuration.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVpcEndpointServiceConfigurationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "service_id" in value:
        pairs.append((f"{key_prefix}ServiceId", str(value["service_id"])))
    if "private_dns_name" in value:
        pairs.append((f"{key_prefix}PrivateDnsName", str(value["private_dns_name"])))
    if "remove_private_dns_name" in value:
        pairs.append(
            (
                f"{key_prefix}RemovePrivateDnsName",
                "true" if value["remove_private_dns_name"] else "false",
            )
        )
    if "acceptance_required" in value:
        pairs.append(
            (
                f"{key_prefix}AcceptanceRequired",
                "true" if value["acceptance_required"] else "false",
            )
        )
    if "add_network_load_balancer_arns" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["add_network_load_balancer_arns"],
            pairs,
            f"{key_prefix}AddNetworkLoadBalancerArn",
        )
    if "remove_network_load_balancer_arns" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["remove_network_load_balancer_arns"],
            pairs,
            f"{key_prefix}RemoveNetworkLoadBalancerArn",
        )
    if "add_gateway_load_balancer_arns" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["add_gateway_load_balancer_arns"],
            pairs,
            f"{key_prefix}AddGatewayLoadBalancerArn",
        )
    if "remove_gateway_load_balancer_arns" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["remove_gateway_load_balancer_arns"],
            pairs,
            f"{key_prefix}RemoveGatewayLoadBalancerArn",
        )
    if "add_supported_ip_address_types" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["add_supported_ip_address_types"],
            pairs,
            f"{key_prefix}AddSupportedIpAddressType",
        )
    if "remove_supported_ip_address_types" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["remove_supported_ip_address_types"],
            pairs,
            f"{key_prefix}RemoveSupportedIpAddressType",
        )
    if "add_supported_regions" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["add_supported_regions"], pairs, f"{key_prefix}AddSupportedRegion"
        )
    if "remove_supported_regions" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["remove_supported_regions"],
            pairs,
            f"{key_prefix}RemoveSupportedRegion",
        )
