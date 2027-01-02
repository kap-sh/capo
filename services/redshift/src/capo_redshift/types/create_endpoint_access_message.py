"""Generated from Smithy shape ``com.amazonaws.redshift#CreateEndpointAccessMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string
    import capo_redshift.types.vpc_security_group_id_list


class CreateEndpointAccessMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The cluster identifier of the cluster to access.</p>"""
    resource_owner: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Web Services account ID of the owner of the cluster. This is only required if the cluster is in another Amazon Web Services account.</p>"""
    endpoint_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The Redshift-managed VPC endpoint name.</p> <p>An endpoint name must contain 1-30 characters. Valid characters are A-Z, a-z, 0-9, and hyphen(-). The first character must be a letter. The name can't contain two consecutive hyphens or end with a hyphen.</p>"""
    subnet_group_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The subnet group from which Amazon Redshift chooses the subnet to deploy the endpoint.</p>"""
    vpc_security_group_ids: NotRequired[
        "capo_redshift.types.vpc_security_group_id_list.VpcSecurityGroupIdList"
    ]
    """<p>The security group that defines the ports, protocols, and sources for inbound traffic that you are authorizing into your endpoint.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateEndpointAccessMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "resource_owner" in value:
        pairs.append((f"{key_prefix}ResourceOwner", str(value["resource_owner"])))
    if "endpoint_name" in value:
        pairs.append((f"{key_prefix}EndpointName", str(value["endpoint_name"])))
    if "subnet_group_name" in value:
        pairs.append((f"{key_prefix}SubnetGroupName", str(value["subnet_group_name"])))
    if "vpc_security_group_ids" in value:
        import capo_redshift.types.vpc_security_group_id_list

        capo_redshift.types.vpc_security_group_id_list._serialize_query(
            value["vpc_security_group_ids"], pairs, f"{key_prefix}VpcSecurityGroupIds"
        )
