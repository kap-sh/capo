"""Generated from Smithy shape ``com.amazonaws.redshift#RevokeClusterSecurityGroupIngressMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class RevokeClusterSecurityGroupIngressMessage(TypedDict, closed=True):
    cluster_security_group_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the security Group from which to revoke the ingress rule.</p>"""
    cidrip: NotRequired["capo_redshift.types.string.String"]
    """<p>The IP range for which to revoke access. This range must be a valid Classless Inter-Domain Routing (CIDR) block of IP addresses. If <code>CIDRIP</code> is specified, <code>EC2SecurityGroupName</code> and <code>EC2SecurityGroupOwnerId</code> cannot be provided. </p>"""
    ec2_security_group_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the EC2 Security Group whose access is to be revoked. If <code>EC2SecurityGroupName</code> is specified, <code>EC2SecurityGroupOwnerId</code> must also be provided and <code>CIDRIP</code> cannot be provided. </p>"""
    ec2_security_group_owner_id: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Web Services account number of the owner of the security group specified in the <code>EC2SecurityGroupName</code> parameter. The Amazon Web Services access key ID is not an acceptable value. If <code>EC2SecurityGroupOwnerId</code> is specified, <code>EC2SecurityGroupName</code> must also be provided. and <code>CIDRIP</code> cannot be provided. </p> <p>Example: <code>111122223333</code> </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RevokeClusterSecurityGroupIngressMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_security_group_name" in value:
        pairs.append(
            (
                f"{key_prefix}ClusterSecurityGroupName",
                str(value["cluster_security_group_name"]),
            )
        )
    if "cidrip" in value:
        pairs.append((f"{key_prefix}CIDRIP", str(value["cidrip"])))
    if "ec2_security_group_name" in value:
        pairs.append(
            (f"{key_prefix}EC2SecurityGroupName", str(value["ec2_security_group_name"]))
        )
    if "ec2_security_group_owner_id" in value:
        pairs.append(
            (
                f"{key_prefix}EC2SecurityGroupOwnerId",
                str(value["ec2_security_group_owner_id"]),
            )
        )
