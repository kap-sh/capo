"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpointRdsOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_endpoint_port_number
    import capo_ec2.types.verified_access_endpoint_protocol
    import capo_ec2.types.verified_access_endpoint_subnet_id_list


class VerifiedAccessEndpointRdsOptions(TypedDict, closed=True):
    protocol: NotRequired[
        "capo_ec2.types.verified_access_endpoint_protocol.VerifiedAccessEndpointProtocol"
    ]
    """<p>The protocol.</p>"""
    port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The port.</p>"""
    rds_db_instance_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the RDS instance.</p>"""
    rds_db_cluster_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the DB cluster.</p>"""
    rds_db_proxy_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the RDS proxy.</p>"""
    rds_endpoint: NotRequired["capo_ec2.types.string.String"]
    """<p>The RDS endpoint.</p>"""
    subnet_ids: NotRequired[
        "capo_ec2.types.verified_access_endpoint_subnet_id_list.VerifiedAccessEndpointSubnetIdList"
    ]
    """<p>The IDs of the subnets.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpointRdsOptions:
    out: VerifiedAccessEndpointRdsOptions = {}  # type: ignore[typeddict-item]
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        import capo_ec2.types.verified_access_endpoint_protocol

        out["protocol"] = (
            capo_ec2.types.verified_access_endpoint_protocol._deserialize_ec2_query(
                child_protocol
            )
        )
    child_port = el.find("port")
    if child_port is not None:
        out["port"] = int(child_port.text or "")
    child_rds_db_instance_arn = el.find("rdsDbInstanceArn")
    if child_rds_db_instance_arn is not None:
        out["rds_db_instance_arn"] = str(child_rds_db_instance_arn.text or "")
    child_rds_db_cluster_arn = el.find("rdsDbClusterArn")
    if child_rds_db_cluster_arn is not None:
        out["rds_db_cluster_arn"] = str(child_rds_db_cluster_arn.text or "")
    child_rds_db_proxy_arn = el.find("rdsDbProxyArn")
    if child_rds_db_proxy_arn is not None:
        out["rds_db_proxy_arn"] = str(child_rds_db_proxy_arn.text or "")
    child_rds_endpoint = el.find("rdsEndpoint")
    if child_rds_endpoint is not None:
        out["rds_endpoint"] = str(child_rds_endpoint.text or "")
    child_subnet_ids = el.find("subnetIdSet")
    if child_subnet_ids is not None:
        import capo_ec2.types.verified_access_endpoint_subnet_id_list

        out["subnet_ids"] = (
            capo_ec2.types.verified_access_endpoint_subnet_id_list._deserialize_ec2_query(
                child_subnet_ids
            )
        )
    return out
