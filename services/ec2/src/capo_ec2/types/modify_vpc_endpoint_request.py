"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVpcEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.dns_options_specification
    import capo_ec2.types.ip_address_type
    import capo_ec2.types.string
    import capo_ec2.types.subnet_configurations_list
    import capo_ec2.types.vpc_endpoint_id
    import capo_ec2.types.vpc_endpoint_route_table_id_list
    import capo_ec2.types.vpc_endpoint_security_group_id_list
    import capo_ec2.types.vpc_endpoint_subnet_id_list


class ModifyVpcEndpointRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    vpc_endpoint_id: NotRequired["capo_ec2.types.vpc_endpoint_id.VpcEndpointId"]
    """<p>The ID of the endpoint.</p>"""
    reset_policy: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>(Gateway endpoint) Specify <code>true</code> to reset the policy document to the default policy. The default policy allows full access to the service.</p>"""
    policy_document: NotRequired["capo_ec2.types.string.String"]
    """<p>(Interface and gateway endpoints) A policy to attach to the endpoint that controls access to the service. The policy must be in valid JSON format.</p>"""
    add_route_table_ids: NotRequired[
        "capo_ec2.types.vpc_endpoint_route_table_id_list.VpcEndpointRouteTableIdList"
    ]
    """<p>(Gateway endpoint) The IDs of the route tables to associate with the endpoint.</p>"""
    remove_route_table_ids: NotRequired[
        "capo_ec2.types.vpc_endpoint_route_table_id_list.VpcEndpointRouteTableIdList"
    ]
    """<p>(Gateway endpoint) The IDs of the route tables to disassociate from the endpoint.</p>"""
    add_subnet_ids: NotRequired[
        "capo_ec2.types.vpc_endpoint_subnet_id_list.VpcEndpointSubnetIdList"
    ]
    """<p>(Interface and Gateway Load Balancer endpoints) The IDs of the subnets in which to serve the endpoint. For a Gateway Load Balancer endpoint, you can specify only one subnet.</p>"""
    remove_subnet_ids: NotRequired[
        "capo_ec2.types.vpc_endpoint_subnet_id_list.VpcEndpointSubnetIdList"
    ]
    """<p>(Interface endpoint) The IDs of the subnets from which to remove the endpoint.</p>"""
    add_security_group_ids: NotRequired[
        "capo_ec2.types.vpc_endpoint_security_group_id_list.VpcEndpointSecurityGroupIdList"
    ]
    """<p>(Interface endpoint) The IDs of the security groups to associate with the endpoint network interfaces.</p>"""
    remove_security_group_ids: NotRequired[
        "capo_ec2.types.vpc_endpoint_security_group_id_list.VpcEndpointSecurityGroupIdList"
    ]
    """<p>(Interface endpoint) The IDs of the security groups to disassociate from the endpoint network interfaces.</p>"""
    ip_address_type: NotRequired["capo_ec2.types.ip_address_type.IpAddressType"]
    """<p>The IP address type for the endpoint.</p>"""
    dns_options: NotRequired[
        "capo_ec2.types.dns_options_specification.DnsOptionsSpecification"
    ]
    """<p>The DNS options for the endpoint.</p>"""
    private_dns_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>(Interface endpoint) Indicates whether a private hosted zone is associated with the VPC.</p>"""
    subnet_configurations: NotRequired[
        "capo_ec2.types.subnet_configurations_list.SubnetConfigurationsList"
    ]
    """<p>The subnet configurations for the endpoint.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVpcEndpointRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "vpc_endpoint_id" in value:
        pairs.append((f"{key_prefix}VpcEndpointId", str(value["vpc_endpoint_id"])))
    if "reset_policy" in value:
        pairs.append(
            (f"{key_prefix}ResetPolicy", "true" if value["reset_policy"] else "false")
        )
    if "policy_document" in value:
        pairs.append((f"{key_prefix}PolicyDocument", str(value["policy_document"])))
    if "add_route_table_ids" in value:
        import capo_ec2.types.vpc_endpoint_route_table_id_list

        capo_ec2.types.vpc_endpoint_route_table_id_list._serialize_ec2_query(
            value["add_route_table_ids"], pairs, f"{key_prefix}AddRouteTableId"
        )
    if "remove_route_table_ids" in value:
        import capo_ec2.types.vpc_endpoint_route_table_id_list

        capo_ec2.types.vpc_endpoint_route_table_id_list._serialize_ec2_query(
            value["remove_route_table_ids"], pairs, f"{key_prefix}RemoveRouteTableId"
        )
    if "add_subnet_ids" in value:
        import capo_ec2.types.vpc_endpoint_subnet_id_list

        capo_ec2.types.vpc_endpoint_subnet_id_list._serialize_ec2_query(
            value["add_subnet_ids"], pairs, f"{key_prefix}AddSubnetId"
        )
    if "remove_subnet_ids" in value:
        import capo_ec2.types.vpc_endpoint_subnet_id_list

        capo_ec2.types.vpc_endpoint_subnet_id_list._serialize_ec2_query(
            value["remove_subnet_ids"], pairs, f"{key_prefix}RemoveSubnetId"
        )
    if "add_security_group_ids" in value:
        import capo_ec2.types.vpc_endpoint_security_group_id_list

        capo_ec2.types.vpc_endpoint_security_group_id_list._serialize_ec2_query(
            value["add_security_group_ids"], pairs, f"{key_prefix}AddSecurityGroupId"
        )
    if "remove_security_group_ids" in value:
        import capo_ec2.types.vpc_endpoint_security_group_id_list

        capo_ec2.types.vpc_endpoint_security_group_id_list._serialize_ec2_query(
            value["remove_security_group_ids"],
            pairs,
            f"{key_prefix}RemoveSecurityGroupId",
        )
    if "ip_address_type" in value:
        import capo_ec2.types.ip_address_type

        capo_ec2.types.ip_address_type._serialize_ec2_query(
            value["ip_address_type"], pairs, f"{key_prefix}IpAddressType"
        )
    if "dns_options" in value:
        import capo_ec2.types.dns_options_specification

        capo_ec2.types.dns_options_specification._serialize_ec2_query(
            value["dns_options"], pairs, f"{key_prefix}DnsOptions"
        )
    if "private_dns_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}PrivateDnsEnabled",
                "true" if value["private_dns_enabled"] else "false",
            )
        )
    if "subnet_configurations" in value:
        import capo_ec2.types.subnet_configurations_list

        capo_ec2.types.subnet_configurations_list._serialize_ec2_query(
            value["subnet_configurations"], pairs, f"{key_prefix}SubnetConfiguration"
        )
