"""Generated from Smithy shape ``com.amazonaws.rds#AuthorizeDBSecurityGroupIngressMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string


class AuthorizeDBSecurityGroupIngressMessage(TypedDict, closed=True):
    db_security_group_name: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the DB security group to add authorization to.</p>"""
    cidrip: NotRequired["capo_rds.types.string.String"]
    """<p>The IP range to authorize.</p>"""
    ec2_security_group_name: NotRequired["capo_rds.types.string.String"]
    """<p>Name of the EC2 security group to authorize. For VPC DB security groups, <code>EC2SecurityGroupId</code> must be provided. Otherwise, <code>EC2SecurityGroupOwnerId</code> and either <code>EC2SecurityGroupName</code> or <code>EC2SecurityGroupId</code> must be provided.</p>"""
    ec2_security_group_id: NotRequired["capo_rds.types.string.String"]
    """<p>Id of the EC2 security group to authorize. For VPC DB security groups, <code>EC2SecurityGroupId</code> must be provided. Otherwise, <code>EC2SecurityGroupOwnerId</code> and either <code>EC2SecurityGroupName</code> or <code>EC2SecurityGroupId</code> must be provided.</p>"""
    ec2_security_group_owner_id: NotRequired["capo_rds.types.string.String"]
    """<p>Amazon Web Services account number of the owner of the EC2 security group specified in the <code>EC2SecurityGroupName</code> parameter. The Amazon Web Services access key ID isn't an acceptable value. For VPC DB security groups, <code>EC2SecurityGroupId</code> must be provided. Otherwise, <code>EC2SecurityGroupOwnerId</code> and either <code>EC2SecurityGroupName</code> or <code>EC2SecurityGroupId</code> must be provided.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AuthorizeDBSecurityGroupIngressMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_security_group_name" in value:
        pairs.append(
            (f"{key_prefix}DBSecurityGroupName", str(value["db_security_group_name"]))
        )
    if "cidrip" in value:
        pairs.append((f"{key_prefix}CIDRIP", str(value["cidrip"])))
    if "ec2_security_group_name" in value:
        pairs.append(
            (f"{key_prefix}EC2SecurityGroupName", str(value["ec2_security_group_name"]))
        )
    if "ec2_security_group_id" in value:
        pairs.append(
            (f"{key_prefix}EC2SecurityGroupId", str(value["ec2_security_group_id"]))
        )
    if "ec2_security_group_owner_id" in value:
        pairs.append(
            (
                f"{key_prefix}EC2SecurityGroupOwnerId",
                str(value["ec2_security_group_owner_id"]),
            )
        )
