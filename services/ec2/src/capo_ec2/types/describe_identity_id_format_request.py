"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeIdentityIdFormatRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class DescribeIdentityIdFormatRequest(TypedDict, closed=True):
    resource: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of resource: <code>bundle</code> | <code>conversion-task</code> | <code>customer-gateway</code> | <code>dhcp-options</code> | <code>elastic-ip-allocation</code> | <code>elastic-ip-association</code> | <code>export-task</code> | <code>flow-log</code> | <code>image</code> | <code>import-task</code> | <code>instance</code> | <code>internet-gateway</code> | <code>network-acl</code> | <code>network-acl-association</code> | <code>network-interface</code> | <code>network-interface-attachment</code> | <code>prefix-list</code> | <code>reservation</code> | <code>route-table</code> | <code>route-table-association</code> | <code>security-group</code> | <code>snapshot</code> | <code>subnet</code> | <code>subnet-cidr-block-association</code> | <code>volume</code> | <code>vpc</code> | <code>vpc-cidr-block-association</code> | <code>vpc-endpoint</code> | <code>vpc-peering-connection</code> | <code>vpn-connection</code> | <code>vpn-gateway</code> </p>"""
    principal_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the principal, which can be an IAM role, IAM user, or the root user.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeIdentityIdFormatRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource" in value:
        pairs.append((f"{key_prefix}Resource", str(value["resource"])))
    if "principal_arn" in value:
        pairs.append((f"{key_prefix}PrincipalArn", str(value["principal_arn"])))
