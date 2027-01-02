"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVerifiedAccessEndpointRdsOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.create_verified_access_endpoint_subnet_id_list
    import capo_ec2.types.rds_db_cluster_arn
    import capo_ec2.types.rds_db_instance_arn
    import capo_ec2.types.rds_db_proxy_arn
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_endpoint_port_number
    import capo_ec2.types.verified_access_endpoint_protocol


class CreateVerifiedAccessEndpointRdsOptions(TypedDict, closed=True):
    protocol: NotRequired[
        "capo_ec2.types.verified_access_endpoint_protocol.VerifiedAccessEndpointProtocol"
    ]
    """<p>The protocol.</p>"""
    port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The port.</p>"""
    rds_db_instance_arn: NotRequired[
        "capo_ec2.types.rds_db_instance_arn.RdsDbInstanceArn"
    ]
    """<p>The ARN of the RDS instance.</p>"""
    rds_db_cluster_arn: NotRequired["capo_ec2.types.rds_db_cluster_arn.RdsDbClusterArn"]
    """<p>The ARN of the DB cluster.</p>"""
    rds_db_proxy_arn: NotRequired["capo_ec2.types.rds_db_proxy_arn.RdsDbProxyArn"]
    """<p>The ARN of the RDS proxy.</p>"""
    rds_endpoint: NotRequired["capo_ec2.types.string.String"]
    """<p>The RDS endpoint.</p>"""
    subnet_ids: NotRequired[
        "capo_ec2.types.create_verified_access_endpoint_subnet_id_list.CreateVerifiedAccessEndpointSubnetIdList"
    ]
    """<p>The IDs of the subnets. You can specify only one subnet per Availability Zone.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVerifiedAccessEndpointRdsOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "protocol" in value:
        import capo_ec2.types.verified_access_endpoint_protocol

        capo_ec2.types.verified_access_endpoint_protocol._serialize_ec2_query(
            value["protocol"], pairs, f"{key_prefix}Protocol"
        )
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
    if "rds_db_instance_arn" in value:
        pairs.append(
            (f"{key_prefix}RdsDbInstanceArn", str(value["rds_db_instance_arn"]))
        )
    if "rds_db_cluster_arn" in value:
        pairs.append((f"{key_prefix}RdsDbClusterArn", str(value["rds_db_cluster_arn"])))
    if "rds_db_proxy_arn" in value:
        pairs.append((f"{key_prefix}RdsDbProxyArn", str(value["rds_db_proxy_arn"])))
    if "rds_endpoint" in value:
        pairs.append((f"{key_prefix}RdsEndpoint", str(value["rds_endpoint"])))
    if "subnet_ids" in value:
        import capo_ec2.types.create_verified_access_endpoint_subnet_id_list

        capo_ec2.types.create_verified_access_endpoint_subnet_id_list._serialize_ec2_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetId"
        )
