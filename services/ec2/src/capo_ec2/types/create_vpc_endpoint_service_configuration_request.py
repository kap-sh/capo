"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVpcEndpointServiceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list
    import capo_ec2.types.value_string_list


class CreateVpcEndpointServiceConfigurationRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    acceptance_required: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether requests from service consumers to create an endpoint to your service must be accepted manually.</p>"""
    private_dns_name: NotRequired["capo_ec2.types.string.String"]
    """<p>(Interface endpoint configuration) The private DNS name to assign to the VPC endpoint service.</p>"""
    network_load_balancer_arns: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the Network Load Balancers.</p>"""
    gateway_load_balancer_arns: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the Gateway Load Balancers.</p>"""
    supported_ip_address_types: NotRequired[
        "capo_ec2.types.value_string_list.ValueStringList"
    ]
    """<p>The supported IP address types. The possible values are <code>ipv4</code> and <code>ipv6</code>.</p>"""
    supported_regions: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The Regions from which service consumers can access the service.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">How to ensure idempotency</a>.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to associate with the service.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVpcEndpointServiceConfigurationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "acceptance_required" in value:
        pairs.append(
            (
                f"{key_prefix}AcceptanceRequired",
                "true" if value["acceptance_required"] else "false",
            )
        )
    if "private_dns_name" in value:
        pairs.append((f"{key_prefix}PrivateDnsName", str(value["private_dns_name"])))
    if "network_load_balancer_arns" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["network_load_balancer_arns"],
            pairs,
            f"{key_prefix}NetworkLoadBalancerArn",
        )
    if "gateway_load_balancer_arns" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["gateway_load_balancer_arns"],
            pairs,
            f"{key_prefix}GatewayLoadBalancerArn",
        )
    if "supported_ip_address_types" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["supported_ip_address_types"],
            pairs,
            f"{key_prefix}SupportedIpAddressType",
        )
    if "supported_regions" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["supported_regions"], pairs, f"{key_prefix}SupportedRegion"
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
