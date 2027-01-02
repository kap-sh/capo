"""Generated from Smithy shape ``com.amazonaws.rds#RoutingEndpointConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.endpoint_network_type
    import capo_rds.types.routing_endpoint_configuration_parameter_map
    import capo_rds.types.subnet_identifier_list
    import capo_rds.types.vpc_security_group_id_list


class RoutingEndpointConfiguration(TypedDict, closed=True):
    vpc_subnet_ids: NotRequired[
        "capo_rds.types.subnet_identifier_list.SubnetIdentifierList"
    ]
    """<p>The IDs of the subnets in which to create the routing endpoint. Specify subnets in at least two Availability Zones of the same VPC.</p>"""
    vpc_security_group_ids: NotRequired[
        "capo_rds.types.vpc_security_group_id_list.VpcSecurityGroupIdList"
    ]
    """<p>The IDs of the VPC security groups to associate with the routing endpoint. The default is the default security group for the VPC.</p>"""
    network_type: NotRequired[
        "capo_rds.types.endpoint_network_type.EndpointNetworkType"
    ]
    """<p>The network type of the routing endpoint.</p> <p>Default: <code>IPV4</code> </p>"""
    parameters: NotRequired[
        "capo_rds.types.routing_endpoint_configuration_parameter_map.RoutingEndpointConfigurationParameterMap"
    ]
    """<p>The routing parameters to set, as name-value pairs. The valid names depend on the database engine of the DB cluster group. For any parameter that you don't specify, Amazon RDS uses the default value for the engine.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RoutingEndpointConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "vpc_subnet_ids" in value:
        import capo_rds.types.subnet_identifier_list

        capo_rds.types.subnet_identifier_list._serialize_query(
            value["vpc_subnet_ids"], pairs, f"{key_prefix}VpcSubnetIds"
        )
    if "vpc_security_group_ids" in value:
        import capo_rds.types.vpc_security_group_id_list

        capo_rds.types.vpc_security_group_id_list._serialize_query(
            value["vpc_security_group_ids"], pairs, f"{key_prefix}VpcSecurityGroupIds"
        )
    if "network_type" in value:
        import capo_rds.types.endpoint_network_type

        capo_rds.types.endpoint_network_type._serialize_query(
            value["network_type"], pairs, f"{key_prefix}NetworkType"
        )
    if "parameters" in value:
        import capo_rds.types.routing_endpoint_configuration_parameter_map

        capo_rds.types.routing_endpoint_configuration_parameter_map._serialize_query(
            value["parameters"], pairs, f"{key_prefix}Parameters"
        )
