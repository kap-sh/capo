"""Generated from Smithy shape ``com.amazonaws.rds#RoutingEndpointConfigurationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.endpoint_network_type
    import capo_rds.types.integer_optional
    import capo_rds.types.routing_endpoint_configuration_parameter_map
    import capo_rds.types.routing_endpoint_status
    import capo_rds.types.string
    import capo_rds.types.subnet_identifier_list
    import capo_rds.types.vpc_security_group_id_list


class RoutingEndpointConfigurationInfo(TypedDict, closed=True):
    vpc_subnet_ids: NotRequired[
        "capo_rds.types.subnet_identifier_list.SubnetIdentifierList"
    ]
    """<p>The IDs of the subnets in which the routing endpoint is created.</p>"""
    vpc_security_group_ids: NotRequired[
        "capo_rds.types.vpc_security_group_id_list.VpcSecurityGroupIdList"
    ]
    """<p>The IDs of the VPC security groups that are associated with the routing endpoint.</p>"""
    network_type: NotRequired[
        "capo_rds.types.endpoint_network_type.EndpointNetworkType"
    ]
    """<p>The network type of the routing endpoint.</p>"""
    status: NotRequired["capo_rds.types.routing_endpoint_status.RoutingEndpointStatus"]
    """<p>The status of the routing endpoint.</p> <p>Valid Values:</p> <ul> <li> <p> <code>creating</code> - Amazon RDS is creating the routing endpoint.</p> </li> <li> <p> <code>available</code> - The routing endpoint is ready to use.</p> </li> <li> <p> <code>modifying</code> - Amazon RDS is applying a change to the routing endpoint.</p> </li> <li> <p> <code>deleting</code> - Amazon RDS is deleting the routing endpoint.</p> </li> <li> <p> <code>incompatible-network</code> - Amazon RDS can't use the network settings of the routing endpoint, for example because a subnet or security group no longer exists.</p> </li> <li> <p> <code>insufficient-resource-limits</code> - Amazon RDS can't create or update the routing endpoint because an Amazon Web Services account quota was reached.</p> </li> </ul>"""
    endpoint: NotRequired["capo_rds.types.string.String"]
    """<p>The DNS address of the router endpoint.</p>"""
    reader_endpoint: NotRequired["capo_rds.types.string.String"]
    """<p>The DNS address of the reader router endpoint.</p>"""
    port: NotRequired["capo_rds.types.integer_optional.IntegerOptional"]
    """<p>The port on which the routing endpoint accepts connections.</p>"""
    vpc_id: NotRequired["capo_rds.types.string.String"]
    """<p>The ID of the VPC of the routing endpoint.</p>"""
    parameters: NotRequired[
        "capo_rds.types.routing_endpoint_configuration_parameter_map.RoutingEndpointConfigurationParameterMap"
    ]
    """<p>The routing parameters of the routing endpoint, as name-value pairs. Includes parameters set to their default values.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: RoutingEndpointConfigurationInfo, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "vpc_subnet_ids" in value:
        import capo_rds.types.subnet_identifier_list

        capo_rds.types.subnet_identifier_list.serialize_query(
            value["vpc_subnet_ids"], pairs, f"{key_prefix}VpcSubnetIds"
        )
    if "vpc_security_group_ids" in value:
        import capo_rds.types.vpc_security_group_id_list

        capo_rds.types.vpc_security_group_id_list.serialize_query(
            value["vpc_security_group_ids"], pairs, f"{key_prefix}VpcSecurityGroupIds"
        )
    if "network_type" in value:
        import capo_rds.types.endpoint_network_type

        capo_rds.types.endpoint_network_type.serialize_query(
            value["network_type"], pairs, f"{key_prefix}NetworkType"
        )
    if "status" in value:
        import capo_rds.types.routing_endpoint_status

        capo_rds.types.routing_endpoint_status.serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "endpoint" in value:
        pairs.append((f"{key_prefix}Endpoint", str(value["endpoint"])))
    if "reader_endpoint" in value:
        pairs.append((f"{key_prefix}ReaderEndpoint", str(value["reader_endpoint"])))
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
    if "vpc_id" in value:
        pairs.append((f"{key_prefix}VpcId", str(value["vpc_id"])))
    if "parameters" in value:
        import capo_rds.types.routing_endpoint_configuration_parameter_map

        capo_rds.types.routing_endpoint_configuration_parameter_map.serialize_query(
            value["parameters"], pairs, f"{key_prefix}Parameters"
        )


def deserialize_query(el: Element) -> RoutingEndpointConfigurationInfo:
    out: RoutingEndpointConfigurationInfo = {}  # type: ignore[typeddict-item]
    child_vpc_subnet_ids = el.find("VpcSubnetIds")
    if child_vpc_subnet_ids is not None:
        import capo_rds.types.subnet_identifier_list

        out["vpc_subnet_ids"] = capo_rds.types.subnet_identifier_list.deserialize_query(
            child_vpc_subnet_ids
        )
    child_vpc_security_group_ids = el.find("VpcSecurityGroupIds")
    if child_vpc_security_group_ids is not None:
        import capo_rds.types.vpc_security_group_id_list

        out["vpc_security_group_ids"] = (
            capo_rds.types.vpc_security_group_id_list.deserialize_query(
                child_vpc_security_group_ids
            )
        )
    child_network_type = el.find("NetworkType")
    if child_network_type is not None:
        import capo_rds.types.endpoint_network_type

        out["network_type"] = capo_rds.types.endpoint_network_type.deserialize_query(
            child_network_type
        )
    child_status = el.find("Status")
    if child_status is not None:
        import capo_rds.types.routing_endpoint_status

        out["status"] = capo_rds.types.routing_endpoint_status.deserialize_query(
            child_status
        )
    child_endpoint = el.find("Endpoint")
    if child_endpoint is not None:
        out["endpoint"] = str(child_endpoint.text or "")
    child_reader_endpoint = el.find("ReaderEndpoint")
    if child_reader_endpoint is not None:
        out["reader_endpoint"] = str(child_reader_endpoint.text or "")
    child_port = el.find("Port")
    if child_port is not None:
        out["port"] = int(child_port.text or "")
    child_vpc_id = el.find("VpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    child_parameters = el.find("Parameters")
    if child_parameters is not None:
        import capo_rds.types.routing_endpoint_configuration_parameter_map

        out["parameters"] = (
            capo_rds.types.routing_endpoint_configuration_parameter_map.deserialize_query(
                child_parameters
            )
        )
    return out
