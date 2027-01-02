"""Generated from Smithy shape ``com.amazonaws.ec2#DisassociateSecurityGroupVpcRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.disassociate_security_group_vpc_security_group_id
    import capo_ec2.types.string


class DisassociateSecurityGroupVpcRequest(TypedDict, closed=True):
    group_id: NotRequired[
        "capo_ec2.types.disassociate_security_group_vpc_security_group_id.DisassociateSecurityGroupVpcSecurityGroupId"
    ]
    """<p>A security group ID.</p>"""
    vpc_id: NotRequired["capo_ec2.types.string.String"]
    """<p>A VPC ID.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DisassociateSecurityGroupVpcRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "group_id" in value:
        pairs.append((f"{key_prefix}GroupId", str(value["group_id"])))
    if "vpc_id" in value:
        pairs.append((f"{key_prefix}VpcId", str(value["vpc_id"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
